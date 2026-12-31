"""jmespath_lab.py - practise AWS CLI --query expressions offline on mock JSON.
The AWS CLI uses the same JMESPath library. Install: pip install jmespath"""
import json
import sys

import jmespath

BUCKETS = {
    "Buckets": [
        {"Name": "devops-drills-lab-logs", "CreationDate": "2026-12-01T05:10:00+00:00"},
        {"Name": "devops-drills-lab-site", "CreationDate": "2026-12-12T06:02:00+00:00"},
        {"Name": "old-test-bucket", "CreationDate": "2026-11-20T07:00:00+00:00"},
    ],
    "Owner": {"DisplayName": "mock-owner", "ID": "mock-canonical-id"},
}

INSTANCES = {
    "Reservations": [
        {"Instances": [
            {"InstanceId": "i-0aaa1111mock", "InstanceType": "t3.micro",
             "State": {"Name": "running"}, "Tags": [{"Key": "Name", "Value": "lab-web"}]},
            {"InstanceId": "i-0bbb2222mock", "InstanceType": "t3.small",
             "State": {"Name": "stopped"}, "Tags": [{"Key": "Name", "Value": "lab-db"}]},
        ]},
        {"Instances": [
            {"InstanceId": "i-0ccc3333mock", "InstanceType": "t3.micro",
             "State": {"Name": "running"}, "Tags": [{"Key": "Env", "Value": "lab"}]},
        ]},
    ]
}

EXPRESSIONS = [
    (BUCKETS, "Buckets[].Name"),
    (BUCKETS, "length(Buckets)"),
    (BUCKETS, "Buckets[?starts_with(Name, 'devops-drills')].Name"),
    (BUCKETS, "sort_by(Buckets, &CreationDate)[-1].Name"),
    (INSTANCES, "Reservations[].Instances[].InstanceId"),
    (INSTANCES, "Reservations[].Instances[?State.Name=='running'][].InstanceId"),
    (INSTANCES, "Reservations[].Instances[].{id: InstanceId, state: State.Name}"),
    (INSTANCES, "Reservations[].Instances[].Tags[?Key=='Name'].Value[]"),
]

if __name__ == "__main__":
    if len(sys.argv) > 1:                       # try your own: python3 jmespath_lab.py 'Buckets[0]'
        print(json.dumps(jmespath.search(sys.argv[1], {**BUCKETS, **INSTANCES})))
    else:
        for doc, expr in EXPRESSIONS:
            print(f"{expr}\n  -> {json.dumps(jmespath.search(expr, doc))}")
