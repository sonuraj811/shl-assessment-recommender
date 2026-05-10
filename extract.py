import os
import re
import json

log_path = r'C:\Users\Sonu Raj\.gemini\antigravity\brain\4ccce1d0-d4ad-48f2-b72d-c563d712e28f\.system_generated\logs\overview.txt'
with open(log_path, 'r', encoding='utf-8') as f:
    content = f.read()

start_idx = content.find('[')
while start_idx != -1:
    if '"entity_id": "4302"' in content[start_idx:start_idx+100]:
        break
    start_idx = content.find('[', start_idx + 1)

if start_idx != -1:
    end_idx = content.find('<truncated', start_idx)
    if end_idx != -1:
        json_str = content[start_idx:end_idx].strip()
        last_brace = json_str.rfind('}')
        if last_brace != -1:
            json_str = json_str[:last_brace+1] + '\n]'
            try:
                data = json.loads(json_str)
                with open(r'c:\Users\Sonu Raj\Desktop\Task prject2\catalogue.json', 'w', encoding='utf-8') as out:
                    json.dump(data, out, indent=2)
                print(f'Successfully extracted {len(data)} items to catalogue.json')
            except Exception as e:
                print('Error parsing JSON:', e)
        else:
            print('Could not find closing brace')
    else:
        print('Could not find <truncated')
else:
    print('Could not find start of JSON')
