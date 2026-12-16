"""OneFeedAPI · Zhihu API · Question deduplication"""
import argparse
import json
from pathlib import Path
from uuid import uuid4

OP = 'zhihu.posts.search'
FIELD = 'query'
OPTIONS = {}


def report(items):

    import re
    from collections import Counter
    counts = Counter()
    for row in items:
        match = re.match(r'https?://(?:www[.])?zhihu[.]com/question/([0-9]+)(?:[/?#]|$)', row.get('url') or '')
        if match:
            counts[match[1]] += 1
    return [{'question': 'https://www.zhihu.com/question/'+qid, 'results': n} for qid,n in counts.most_common()]


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--input', type=Path, help='Saved JSON response')
    mode.add_argument('--live', metavar=FIELD, help='One paid page via the OneFeedAPI Python SDK')
    parser.add_argument('--max-price', help='Maximum USD charge for that page')
    args = parser.parse_args()
    if args.live is not None:
        if not args.max_price or not args.live.strip():
            parser.error('Provide a non-empty input and --max-price')
        from onefeedapi import OneFeedAPI, APIError
        try:
            body = OneFeedAPI().call(OP, {FIELD: args.live.strip(), **OPTIONS},
                                     max_price=args.max_price, idempotency_key=str(uuid4()))
        except APIError as err:
            parser.exit(1, f'HTTP {err.status} · {err.request_id} · billing {err.billing}\n')
    else:
        file = args.input or Path(__file__).with_name('sample.json')
        body = json.loads(file.read_text(encoding='utf-8'))
    if not isinstance(body, dict) or body.get('code', 'ok') != 'ok' or not isinstance(body.get('data'), dict):
        parser.error('Expected a successful response')
    items = (body.get('data') or {}).get('items')
    if not isinstance(items, list) or not all(isinstance(row, dict) for row in items):
        parser.error('Expected data.items. Check the saved response and billing receipt.')
    print(json.dumps({'source': 'live' if args.live else 'file' if args.input else 'demo',
                      'items_received': len(items), 'report': report(items),
                      'has_more': (body.get('page') or {}).get('has_more'),
                      'billing': (body.get('meta') or {}).get('billing')},
                     ensure_ascii=False, indent=2))


if __name__ == '__main__':
    run()
