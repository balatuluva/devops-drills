ID	Week	Question
T1-A1	4	Why must except HTTPError come before except URLError? What goes wrong if they are swapped?
T1-A2	4	A health check reports “connection refused”. Another reports “timed out”. What does each tell you, and what do you check first for each?
T1-A3	4	Your S3 bucket creation shows in CloudTrail Event history but your file upload does not. Why?
T1-A4	4	What does a test stage in a multi-stage Dockerfile give you? Name two benefits.
T1-A5	3	What is the difference between re.search and re.match? Why anchor the pattern with ^?
T1-A6	3	Write a regex with a named group called level that captures INFO, WARN or ERROR. How do you get a dict of named groups from the match?
T1-A7	2	What is the difference between "$@" and $@? What does $? hold?
T1-A8	3	In setup_box.sh, what does each check test: dpkg -s, id -u, cmp -s? Why do they make the script idempotent?
T1-A9	3	When is git rebase -i main safe, and when is it not? How do you update a PR branch you already pushed after rebasing?
T1-A10	3	What is S3 Block Public Access? Is it on for new buckets? Which CLI command shows its settings?

ID	Model answer
T1-A1	HTTPError is a subclass of URLError, and Python runs the first except that matches. Swapped, a 404 is caught as URLError, so it is treated as “unreachable” and the status code is lost.
T1-A2	Refused: the host answered, but nothing is listening on that port (or it rejected you). Check the service is running and its listen address: systemctl status, ss -tlnp. Timed out: no answer at all, usually a firewall or security group dropping packets, or a wrong IP or route. Check the network path and rules.
T1-A3	Bucket creation is a management event, which Event history keeps for 90 days. An upload (PutObject) is a data event, which is not in Event history. It needs a trail or event data store with data events turned on.
T1-A4	The tests run during the build, so a failing test stops the build and no image is made. The final stage copies only what runs, so tests and build tools do not ship: a smaller image with less to attack.
T1-A5	re.match only matches at the start of the string; re.search scans the whole string. Using search with ^ makes “start of line” explicit and stops the pattern matching halfway through a junk line.
T1-A6	(?P<level>INFO|WARN|ERROR); then m.groupdict() gives {'level': 'ERROR'} (or use m.group('level')).
T1-A7	"$@" keeps each argument as one word, even with spaces. Unquoted $@ re-splits on spaces. $? is the exit code of the last command: 0 = success.
T1-A8	dpkg -s PKG: is the package installed? id -u USER: does the user exist? cmp -s A B: are two files identical? The script only acts when the check fails, so a second run changes nothing (changes=0).
T1-A9	Safe on commits only you have, such as your own feature branch. Unsafe on shared branches like main, because others’ history would no longer match. After rebasing a pushed PR branch: git push --force-with-lease.
T1-A10	Four account- or bucket-level settings that override ACLs and policies that would make data public. On by default for new buckets. aws s3api get-public-access-block --bucket NAME.
