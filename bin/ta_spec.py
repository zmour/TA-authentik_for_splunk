"""API description of this add-on, read by ta_core."""
ADDON = "TA-authentik_for_splunk"
ROOT = "ta_authentik_for_splunk"
STREAMS = {'authentik_events': {'sourcetype': 'authentik:event',
                      'spec': {'url': '{url}/api/v3/events/events/',
                               'headers': {'Authorization': 'Bearer {api_token}'},
                               'records': 'results',
                               'time': 'created',
                               'id': 'pk',
                               'order': 'desc',
                               'params': {'ordering': '-created'},
                               'page': {'type': 'page_next',
                                        'path': 'pagination.next',
                                        'param': 'page',
                                        'size_param': 'page_size',
                                        'size': 100}}}}
