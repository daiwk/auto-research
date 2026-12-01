"""MultiVerse scoring contract on already-recorded Boolean verdicts only.

Source: arXiv:2611.37957v1 sections4.3--4.5 and author commit
2dbed79133752118d58a3ee367f3fa9f0fbac3c8 results/summary.py.
No actor, user simulator, judge, service simulator, or gold-solution replay.
"""
from __future__ import annotations

from numbers import Integral

REQUIRES_GPU_VALIDATION = False
DIMENSIONS = ('dblevel', 'final_response', 'instruction')


def majority(votes):
    """Three independent recorded Boolean verdicts; missing != failure/pass."""
    if not isinstance(votes, (tuple, list)) or len(votes) != 3:
        raise ValueError('paper policy requires three votes')
    if any(v is not None and type(v) is not bool for v in votes):
        raise ValueError('Boolean or missing votes only')
    if any(v is None for v in votes):
        return None
    return sum(votes) >= 2


def expected_dimensions(task):
    """Applicability comes from task inputs, NEVER from missing judge output."""
    if not isinstance(task, dict):
        raise ValueError('task metadata required')
    applicable = ['dblevel']
    if task.get('reference_response'):
        applicable.append('final_response')
    instructions = task.get('developer_instructions', [])
    if isinstance(instructions, dict):
        instructions = [instructions]
    if isinstance(instructions, list) and any(
        isinstance(instruction, dict) and instruction.get('applicable', True)
        and any(isinstance(rubric, dict) and rubric.get('applicable', True) and bool(rubric.get('rubric'))
                for rubric in (instruction.get('rubrics') or []))
        for instruction in instructions
    ):
        applicable.append('instruction')
    return tuple(dim for dim in DIMENSIONS if dim in applicable)


def score_record(task, assertion, verdicts, *, infrastructure_error=False, skipped=False):
    """Complete-case outcome, matching author summary's explicit status path.

    A known false assertion does not turn an incomplete scoring record into a
    completed failure. Infra failures are separately retryable, not agent
    failure. All applicable verifier dimensions must resolve before scoring.
    """
    if type(infrastructure_error) is not bool or type(skipped) is not bool:
        raise ValueError('Boolean outcome flags required')
    if assertion is not None and type(assertion) is not bool:
        raise ValueError('Boolean assertion required')
    if not isinstance(verdicts, dict) or set(verdicts) - set(DIMENSIONS):
        raise ValueError('known verifier dimensions required')
    if any(v is not None and type(v) is not bool for v in verdicts.values()):
        raise ValueError('Boolean verdicts; no coercion from text or integers')
    required = expected_dimensions(task)
    if any(dim not in required and value is not None for dim, value in verdicts.items()):
        raise ValueError('a non-applicable dimension cannot contain a verdict')
    statuses = {dim: ('not_applicable' if dim not in required else
                      'scored' if type(verdicts.get(dim)) is bool else 'error') for dim in DIMENSIONS}
    if skipped:
        outcome = 'skipped'
    elif infrastructure_error:
        outcome = 'infrastructure_error'
    elif assertion is None or any(statuses[dim] == 'error' for dim in required):
        outcome = 'unscored'
    else:
        outcome = 'success' if assertion and all(verdicts[dim] for dim in required) else 'failure'
    return {'outcome': outcome, 'dimension_status': statuses,
            'in_denominator': outcome in ('success', 'failure'),
            'retryable': outcome == 'infrastructure_error'}


def summarize(records):
    counts = {name: 0 for name in ('success', 'failure', 'unscored', 'infrastructure_error', 'skipped')}
    for record in records:
        if not isinstance(record, dict) or record.get('outcome') not in counts:
            raise ValueError('classified records required')
        counts[record['outcome']] += 1
    denominator = counts['success'] + counts['failure']
    # Author summary's planned denominator retains every visible attempt,
    # including skipped and unresolved records; neither can inflate coverage.
    attempted = sum(counts.values())
    return {**counts, 'denominator': denominator,
            'success_rate': counts['success'] / denominator if denominator else None,
            'scoring_coverage': denominator / attempted if attempted else None}


def diagnostic(seed=42, device='cpu'):
    if isinstance(seed, bool) or not isinstance(seed, Integral) or not 0 <= seed < 2**32 or device != 'cpu':
        raise ValueError('CPU-only diagnostic and unsigned32-bit seed required')
    task = {'reference_response': 'Recorded reference; evaluator-only',
            'developer_instructions': [{'rubrics': [{'rubric': 'Ask before writing'}]}]}
    success = score_record(task, True, dict.fromkeys(DIMENSIONS, majority([True, False, True])))
    failed = score_record(task, True, {'dblevel': True, 'final_response': True, 'instruction': False})
    missing = score_record(task, False, {'dblevel': None, 'final_response': True, 'instruction': True})
    error = score_record(task, True, dict.fromkeys(DIMENSIONS, True), infrastructure_error=True)
    totals = summarize([success, failed, missing, error])
    return {'seed': int(seed), 'device': 'cpu', 'evaluation_tier': 'l1_mechanism',
            'diagnostic_only': True, 'formal_comparison': False, 'promotion_eligible': False,
            'checks': {'missing_not_failed': missing['outcome'] == 'unscored',
                       'infra_excluded': not error['in_denominator'] and error['retryable'],
                       'instruction_separate': failed['outcome'] == 'failure',
                       'complete_case_denominator': totals['denominator'] == 2,
                       'no_fake_judging': majority([True, None, True]) is None},
            'metrics': {'scored_cases': float(totals['denominator']), 'unscored_cases': float(totals['unscored']),
                        'fixture_success_rate': totals['success_rate'], 'fixture_scoring_coverage': totals['scoring_coverage']}}
