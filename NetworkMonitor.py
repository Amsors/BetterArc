import json

def get_network_responses(browser, target_url=None):
    logs = browser.get_log('performance')
    logged_responses = []

    for entry in logs:
        try:
            log_data = json.loads(entry['message'])
            message = log_data.get('message', {})

            if message.get('method') == 'Network.responseReceived':
                params = message.get('params', {})
                response = params.get('response', {})

                if target_url and target_url not in response.get('url', ''):
                    continue

                response_info = {
                    'url': response.get('url'),
                    'status': response.get('status'),
                    'headers': response.get('headers'),
                    'type': params.get('type'),
                    'requestId': params.get('requestId'),
                    'timestamp': entry['timestamp']
                }
                logged_responses.append(response_info)

        except (json.JSONDecodeError, KeyError):
            continue

    return logged_responses


def get_response_body(browser, request_id):
    try:
        result = browser.execute_cdp_cmd('Network.getResponseBody', {
            'requestId': request_id
        })
        return result.get('body', '')
    except Exception as e:
        print(f"无法获取请求 {request_id} 的响应体: {e}")
        return None