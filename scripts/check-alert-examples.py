"""Fail closed if either public Alertmanager example contains a real destination."""
from pathlib import Path
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1] / 'kubernetes/observability'
EXAMPLE = 'https://notifications.invalid/replace-me'


def validate(config):
    receivers = config['receivers']
    found = set()
    for receiver in receivers:
        name = receiver['name']
        if name in found:
            raise ValueError('duplicate receiver')
        found.add(name)
        if name == 'null' and set(receiver) == {'name'}:
            continue
        if set(receiver) != {'name', 'webhook_configs'}:
            raise ValueError('unexpected receiver configuration')
        hooks = receiver['webhook_configs']
        if not hooks or any(h.get('url') != EXAMPLE or 'url_file' in h for h in hooks):
            raise ValueError('use only the public placeholder in webhook examples')
    if found - {'null'} != {'ntfy-critical', 'ntfy-warning', 'ntfy-default'}:
        raise ValueError('unexpected receiver list')


def main():
    values = yaml.safe_load((ROOT / 'kube-prometheus-stack-values.yaml').read_text())
    config = values['alertmanager']['config']
    validate(config)
    if not any(r['name'] == 'null' for r in config['receivers']):
        raise ValueError('missing Watchdog receiver')
    example = yaml.safe_load((ROOT / 'alertmanager-ntfy-configmap.yaml').read_text())
    validate(yaml.safe_load(example['data']['alertmanager.yml']))


if __name__ == '__main__':
    try:
        main()
    except (KeyError, TypeError, AttributeError, ValueError, yaml.YAMLError):
        sys.exit('Check public Alertmanager receiver names and placeholder URLs. Values withheld.')
    print('Public Alertmanager receiver examples passed')
