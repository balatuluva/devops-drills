"""mini_eval.py - a tiny teaching model of IAM identity-policy evaluation.
NOT the AWS engine: no conditions, no NotAction/NotResource, no other policy types.
Rule it models: an explicit Deny wins; otherwise any Allow allows; otherwise implicit deny."""
import fnmatch
import json
import sys


def as_list(x):
    return x if isinstance(x, list) else [x]


def decide(policy, action, resource):
    allowed = False
    for st in as_list(policy["Statement"]):
        a_ok = any(fnmatch.fnmatchcase(action.lower(), a.lower()) for a in as_list(st["Action"]))
        r_ok = any(fnmatch.fnmatchcase(resource, r) for r in as_list(st["Resource"]))
        if a_ok and r_ok:
            if st["Effect"] == "Deny":
                return "explicitDeny"
            allowed = True
    return "allowed" if allowed else "implicitDeny"


if __name__ == "__main__":
    policy = json.load(open(sys.argv[1]))
    bucket = "arn:aws:s3:::devops-drills-lab-bucket"
    for action in ["s3:ListBucket", "s3:GetObject", "s3:PutObject", "s3:DeleteObject"]:
        for res in [bucket, bucket + "/*"]:
            print(f"{action:<16} {res:<42} {decide(policy, action, res)}")
