"""Software engineering: code review, bugs, code behaviour, tests, data, packages and operations.

The records are the public histories, trackers and data files of permissively licensed projects. Nothing that was downloaded is ever run:
git reads histories, `ast` parses Python, and the only programs and queries executed are the ones this file writes itself."""
import ast, datetime, functools, io, ipaddress, itertools, json, os, re, shutil, sqlite3, subprocess, textwrap, time, urllib.error, urllib.parse, zipfile, zoneinfo
from collections import Counter, defaultdict
from ..core import *
from .. import core
from ..families.util import rows, YN
from ..private import lists, named
from ..sources import sector, source

sector("software", "Software engineering", ["5112", "5415", "518"], "Code review, bugs, tests, data, packages and operations: the small decisions developers, release and support engineers take, and that coding agents now take at every step.", {
    "code-review": "Code review & change risk",
    "bug-triage": "Bugs & issue triage",
    "code-behaviour": "Code behaviour",
    "tests-ci": "Tests & continuous integration",
    "data-sql": "Data & SQL",
    "packages-licences": "Packages, licences & releases",
    "config-operations": "Configuration & operations",
})

# ------------------------------------------------------------------ privacy: names, addresses and handles never reach the source rows
TRAILER = re.compile(r"(?im)^[ \t]*(?:[\w-]+-by|cc|cc'd|reviewers?|subscribers?|approved by|reviewed by|submitted by|reported by|tested by|discussed with|obtained from|sponsored by|differential[ -]revision|phabricator|mfc after|mfc with|x-mfc[\w-]*|relnotes|event|change-id|reviewed-on|reviewed-at|auto-submit|commit-queue|tryjob\S*|luci\S*|cq-\S*|run-trybot|trybot\S*|bot-commit|gopherbot|pr-url|part-of|pull[ -]request(?: resolved)?|approved|imported from \S+|fbshipit\S*|ghstack\S*|git-svn-id|original commit\S*|github-pr\S*|fixes|refs?|backport-to|bug|b|issue|tested|test plan|author|date|origin-commit-id|\[pr\S*)[ \t]*:.*$|^\s*(?:cc|/cc|thanks to|patch by|based on (?:a )?patch by|co-authored|on behalf of)\b.*$")
PEOPLE = re.compile(r"(?im)^[ \t]*(?!caused\b)(?:[\w-]+ ){0,2}[\w-]+[- ]by[ \t]*:.*$")
EMAIL = re.compile(r"<?[\w.+-]+@(?!v?\d+\.[\dx*])[\w-]+(?:\.[\w-]+)*\.[A-Za-z][\w-]+>?"); HANDLE = re.compile(r"(?<![\w/@.`\"'(])@[A-Za-z\d][\w-]{1,38}\b(?![/\w.(])"); HOME = re.compile(r"((?:/Users|/home|[A-Z]:\\+Users)[/\\]+)[^/\\\s:\"'<>|]+")
LINKS = re.compile(r"https?://\S+")
MARKS = set("""param params return returns throws exception override overrides see seealso deprecated internal since link code literal inheritdoc generic template type typedef property prop public private protected readonly static class staticmethod classmethod abstractmethod cached_property dataclass wraps test tests before after beforeeach aftereach parameterizedtest nullable nonnull notnull suppresswarnings functionalinterface safevarargs visiblefortesting autowired bean input output component injectable service ngmodule directive pipe optional inject self host hostbinding hostlistener viewchild viewchildren contentchild contentchildren attribute module controller get post put delete patch body query headers media import supports layer container keyframes include mixin extend use if for switch case default defer let else empty placeholder loading error types angular babel vue vitejs nestjs npm latest next beta canary final entry noindex noinline available main sendable published state binding environment objc escaping discardableresult composable preview keep jvmstatic main_actor mainactor immutable mustcallsuper required experimental ignore ts-ignore ts-expect-error ts-nocheck jest pytest skip skipif flaky slow xfail fixture api_view register staticfiles admin action expectedfailure torch jit no_grad overload typing_extensions define tag group since brief details note todo author version package subpackage var global access see example examples default description summary remarks alpha packagedocumentation defaultvalue satisfies enum implements interface method function callback event fires listens yields yield async namespace memberof license preserve file fileoverview suppress export const""".split())
def _mark(m): return m.group(0) if m.group(0)[1:].lower() in MARKS or re.match(r" +(?:decorator|annotation|directive|tag|rule|block|attribute|macro)s?\b", m.string[m.end():m.end() + 14]) else "@user"
def private(s): return HOME.sub(r"\1user", HANDLE.sub(_mark, EMAIL.sub("[address]", s)))
CODE_EMAIL = re.compile(r"<?\b\w[\w.+-]*@[\w-]+(?:\.[\w-]+)*\.(?:com|org|net|edu|io|dev|de|fr|uk|cn|jp|ru|nl|ch|se|in|br|it|eu|me|info|ai|co|gov|be|at|pl|cz|fi|no|dk|es|ca|au|nz|kr)\b>?"); CODE_HANDLE = re.compile(r"(?i)(\b(?:todo|fixme|xxx|hack|note|by|cc|thanks(?: to)?|credits?(?: to)?|author:?|ask|ping|reported|suggested)[ (:]{1,3})@[a-z\d][\w-]{1,38}"); CODE_NAME = re.compile(r"(?im)(@author:?[ \t]+|\b(?:todo|fixme|xxx) ?\(|^\W*(?:authors?|written by|contributed by|maintainer)[ \t]*:?[ \t]+)[A-Za-z][^\n)*]{1,60}")
SIGNED = re.compile(r"(?im)^([ \t>]*(?:many thanks|thanks(?: (?:a lot|in advance|again|so much))?|thank you(?: (?:very much|in advance|so much))?|(?:kind |best |warm )?regards|best(?: wishes)?|cheers|sincerely|yours)[,.!]*)[ \t]*\n+[ \t]*-*[ \t]*(?-i:[A-Z][\w'-]+(?: [A-Z][\w.'-]*){0,2})[ \t]*[.!]?$")
HOME2 = re.compile(r"(?i)((?:/users|/home|[a-z]:[\\/]+users)[\\/]+)(?!user\b)[^/\\\s:\"'<>|]+(?=[\\/])"); KEYS = re.compile(r"\b(?:AIza|gh[pousr]_|github_pat_|sk-|AKIA|ASIA|xox[abp]-|eyJ)[\w-]{12,}(?:\.[\w-]+)*"); IPV4 = re.compile(r"(?<![\w.])(?!(?:127|169\.254|192\.168|172\.(?:1[6-9]|2\d|3[01])|22[4-9]|2[3-5]\d)\.)(?:[2-9]\d|1\d\d|2[01]\d|22[0-3])(?:\.(?:25[0-5]|2[0-4]\d|1?\d?\d)){3}(?![\w.]*\d)")
ORGS = set("golang google googleapis grpc kubernetes kubernetes-sigs flutter dart-lang pytorch rust-lang llvm microsoft facebook tensorflow numpy scipy python cython nodejs electron docker containerd moby opencontainers prometheus etcd-io coredns cri-o cilium projectcalico helm istio envoyproxy hashicorp aws azure awslabs googlecloudplatform nvidia intel amd rocm apple swiftlang jetbrains gradle android firebase actions github git spf13 pkg stretchr gorilla uber-go sirupsen onnx openai huggingface triton-lang vercel vuejs angular vitejs babel eslint webpack xtermjs tokio-rs serde-rs home-assistant openssl curl torvalds systemd user".split())
REPOS = re.compile(r"(?i)\b(github\.com[/:]|gitlab\.com[/:]|bitbucket\.org/)([\w.-]+)(?=/)")
ONE = r"[A-ZÀ-Þ][\w'’-]*[a-zà-ÿ][\w'’-]*"; NAME = ONE + r"(?: (?:[A-Z]\.?|de|da|van|von|der|den|la|le|al|bin))*(?: " + ONE + r"){1,2}"; NAMES = r"(?:%s)(?:(?:, (?:and )?| and | & )(?:%s))*" % (NAME, NAME)
SIGNOFF = re.compile(r"(?im)^[ \t>]*(?:trust|(?!assisted-|generated-|x-|signed-by: ?/)[a-z][\w*-]*-by)[ \t]*:(?!.*\b(?:claude|copilot|codex|gemini|cursor|chatgpt|gpt|llm|ai)\b).*$|(?i:(?<![\w-])(?:signed-off|co-authored|co-developed|reviewed|reported|tested|acked|suggested)-by): (?!(?i:[^\n\[]*\b(?:claude|copilot|codex|gemini|cursor|chatgpt|gpt|llm|ai)\b))[^\n\[:]{2,50}\[address\]"); CROWD = re.compile(r"(?:(?:" + ONE + r"|[A-Z]\.)\s+){0,4}\[address\](?:,\s+(?:(?:" + ONE + r"|[A-Z]\.)\s+){0,4}\[address\])+")          # a line that says which program helped names nobody
THANK = re.compile(r"\b((?:[Mm]any |[Bb]ig )?[Tt]hanks?(?: [Yy]ou)?(?: also)?(?: to)?,? )(?!(?:[Yy]ou|And|For|to|the|you|a|all|for|in|him|her|them|it|this|that|everyone|everybody|your|his|their|our|my|both|again|author|claude|co-?pilot)\b)((?:[\w.'’-]+(?:,?\sand\s|,\s|\s&\s|\s)){0,11}?[\w.'’-]+)(?=\s(?:for|from [A-Z]\w+ for)\b)"); HELPED = re.compile(r"((?:,\s(?:and\s)?|\sand\s|^and |\[name\]\s)(?:to\s)?)(" + NAMES.replace(" ", r"\s") + r")(?=\sfor\s(?:the |his |her |their |an? )?(?:initial |first |test |original |bug )?(?:reports?|reviews?|patch|patches|tests?|advice|guidance|suggest\w+|help|idea|fix|implementation)\b)")
MAILED = re.compile(r"\b(?!(?:Added?|Updated?|Moved?|Removed?|By|From|To|Commit|Author)\b)" + NAMES + r"(?=,? [(<]?(?:\[address\]|@user\b))"); REVIEWED = re.compile(r"(?m)(\()" + NAME + r"(?=\)[:.]?$)"); LISTED = re.compile(r"(\b(?:AUTHORS|MAINTAINERS|CONTRIBUTORS|\.?mailmap)\b[^\n]{0,30}?\b(?:[Aa]dd(?:ed)?|[Uu]pdate|[Rr]emove|[Rr]eplace|for)\b )(" + NAMES + r")|(\b[Aa]dd )(" + NAME + r")(?= (?:to (?:the )?(?:GDE|contributors?|collaborators?|DevRel|team)|as (?:an? |the )?(?:[\w-]+ ){0,3}(?:contributor|author|maintainer|reviewer|collaborator|owner|member|committer|triager)))"); BESIDE = re.compile(r"(?<=\[name\])((?:, (?:and )?| and | & ))(" + NAME + r")|(" + NAME + r")((?:, (?:and )?| and | & ))(?=\[name\])")
ALSO = re.compile(r"(\b[Tt]hanks[^.]{0,160}?\[name\]\sfor\s[^.,]{2,40}?,?\s(?:and\s)?(?:to\s)?)(?!(?:and|the|a|an|to|for|his|her|their|initial|reports?|reviews?|reviewing|reporting|patch|patches|tests?|testing|help|advice|suggestions?|ideas?|fix|fixing|this|that|it|also)\b)([\w-]+(?:(?:,?\sand\s|,\s)[\w-]+)*)(?=\sfor\s(?:the\s|his\s|her\s|their\s)?(?:initial\s)?(?:reports?|reviews?|patch|patches|tests?|advice|suggest\w+)\b)")
THINGS = set("alan wake|mac ventura|mac monterey|mac sonoma|anderson darling|lawrence berkeley|lawrence livermore|sienna cichlid|sierra forest|ada lovelace|ada spark|vera rubin|athena spark|cheri vita|max pool|max mac|max power|max payne|max number|ray client|ray cluster|ray core|ray data|ray serve|ray train|ray tune|elden ring|hunter douglas|hunter world|hunter wilds|robin hood|sid meier|sid meiers|sid meier's|john doe|jane doe|john smith|jane smith".split("|")); NOBODY = re.compile(r"(?i)(?:mon|tue|wed|thu|fri|sat|sun) (?:jan|feb|mar|apr|may|june?|july?|aug|sept?|oct|nov|dec)\b|\w{3,}\. "); DEVICES = set("shelly texas automatic package packaging signing kubernetes claude copilot openai github gitlab cursor".split());
SPOKE = re.compile(r"\b(?!(?:As|After|However|Also|But|And|When|Then|Since|While)\b)(" + NAMES + r")(?=(?:,? (?:has |have |had |also |kindly |rightly |correctly )?(noticed|pointed (?:out|to)|suggested|proposed|agreed|mentioned|spotted|volunteered|complained|forgot|objected|found|discovered|reported|said|says|asked|wrote|broke|introduced)\b))")
CREDITED = re.compile(r"(\b(?:[Tt]hanks?(?: you)?(?: to)?|[Cc]redits?(?: goes)?(?: to)?|[Cc]ourtesy of|[Bb]iography of|[Rr]egards|[Cc]heers|[Mm]yself and|[Vv]olunteer),? )(?!You\b|And\b)(" + NAMES + r")|(\b(?:per|according to|discuss(?:ion|ed|ions) with|as told by|help (?:of|from)|asked|blame) )(" + NAME + r")")
CREW_FILE = re.compile(r"(?i)(?:^|/)(?:(?:code_?)?owners|maintainers|authors|contributors|credits|thanks|\.?mailmap|committers?[\w-]*)(?:\.\w+)?$|(?:^|/)bios/[^/]+$"); START = re.compile(r"(?:(?:A|The|An|Add|Added|Adds|Also|Update|Updated|Updating|Remove|Removed|Removing|Replace|Move|New|Fix|Fixed|Change|Use|Make|Merge|Drop|Set|Split|Rename|Clean|Correct|Sort|Assign|Volunteer|As|In|On|For|With|This|That|Since|Subject|Message|Project|Mr|Sync|Bump|Retire|Mark|Claim|Take|Step|Request|Nominate) )+")
FOLDER = re.compile(r"(?i)([a-z]:[\\/]+users[\\/]+user) [^\\/\n:\"'<>|]{1,30}(?=[\\/])"); HEAD = re.compile(r"((?:\b(?:by|from|[Tt]hanks(?: to)?|and|with)|,) )(" + ONE + r") (?=\[name\])"); TAIL = re.compile(r"(?<=\[name\]) (" + ONE + r"(?: " + ONE + r")?)(?=[.,;:)\]]|\s*$| for\b| and\b| from\b)", re.M)
@functools.lru_cache(1 << 16)
def nameless(s, commit=True):
    """The running text of a commit or an issue without the people in it: who reported, reviewed, wrote or broke something. Uses the shared list of names, and the phrases in which such texts name people."""
    s = FOLDER.sub(r"\1 name", SIGNOFF.sub("", s)); s = CROWD.sub("[name]", s) if s.count("[address]") > 1 else s; rounds = re.search(r"(?m)^\W*[vV]\d+\b", s); keep = lambda n: bool(set(re.split(r"[ -]", n)) & NOTNAMES) or " ".join(n.lower().split()[:2]).rstrip(".,") in THINGS or n.lower().split()[0] in DEVICES or NOBODY.match(n)
    for a, _, c in reversed(named(s)):
        if not keep(s[a:c]): s = s[:a] + "[name]" + s[c:]
    known = lambda n: n.split()[0].lower() in lists()[0]; s = MAILED.sub(lambda m: m.group() if m.group().split()[0].lower() in DEVICES or m.group().split()[-1] in ("For", "To", "By", "From", "And", "With", "Of", "The") else "[name]", s) if "[address]" in s or "@user" in s else s; s = THANK.sub(lambda m: m.group(1) + "[name]" if all(w[:1].isupper() or w in ("and", "&", "de", "van", "von", "der") for w in m.group(2).replace(",", "").split()) or " " not in m.group(2) else m.group(), s)
    s = HELPED.sub(lambda m: m.group() if keep(m.group(2)) else m.group(1) + "[name]", s); s = ALSO.sub(r"\1[name]", ALSO.sub(r"\1[name]", s)); s = SPOKE.sub(lambda m: m.group() if keep(m.group(1)) or re.match("found|disc|rep|sa|asked|wrote|broke|intro|mention", m.group(2)) and not known(m.group(1)) else "[name]", s); s = CREDITED.sub(lambda m: m.group() if keep(m.group(2) or m.group(4)) or m.group(4) and not known(m.group(4)) else (m.group(1) or m.group(3)) + "[name]", s); s = REVIEWED.sub(lambda m: m.group() if keep(m.group()[1:]) or not (rounds or m.group()[1:].split()[0].lower() in lists()[0]) else "([name]", s) if commit else s; s = LISTED.sub(lambda m: m.group() if keep(m.group(2) or m.group(4)) else (m.group(1) or m.group(3)) + "[name]", s)
    for _ in range(3 * ("[name]" in s)): s = BESIDE.sub(lambda m: m.group() if keep(m.group(2) or m.group(3)) else (m.group(1) + "[name]" if m.group(1) else "[name]" + m.group(4)), s)
    s = HEAD.sub(lambda m: m.group() if keep(m.group(2)) else m.group(1), s); s = TAIL.sub(lambda m: m.group() if keep(m.group(1)) else "", s); return re.sub(r"\[name\](?:(?:, (?:and )?| and | & )\[name\])+", "[name]", s)
def private_report(s):
    """A report that a member of the public wrote: also without signatures, all home folders, keys and public network addresses."""
    ip = lambda m: m.group(0) if re.search(r"(?i)(?:version|chrome|chromium|webview2?|sdk|driver|studio|\bv|release|build)\W*[\w.]*\W*$", m.string[max(0, m.start() - 24):m.start()]) else "[ip address]"
    s = re.sub(r"""(?<=[(\["'`])@[A-Za-z\d][\w-]{1,38}\b(?![/\w.(])""", _mark, s); s = re.sub(r"(?i)\b(my name is) (?-i:[A-Z][a-z]+(?: [A-Z][a-z]+)?)|\b(this is) (?-i:[A-Z][a-z]+(?: [A-Z][a-z]+)?)(?= from (?:the )?[A-Z]| here\b)", lambda m: (m.group(1) or m.group(2)) + " [name]", s)
    return REPOS.sub(lambda m: m.group(0) if m.group(2).lower() in ORGS else m.group(1) + "user", SIGNED.sub(r"\1", IPV4.sub(ip, KEYS.sub("[key]", HOME2.sub(r"\1user", private(s))))))
def private_code(s):
    """The same for program code, where most words after an at sign are decorators, annotations, tags or variables."""
    return HOME.sub(r"\1user", CODE_NAME.sub(r"\1name", CODE_HANDLE.sub(r"\1@user", CODE_EMAIL.sub("[address]", s))))
def scrub(b, n=1400):
    """A commit message without trailers, people, links and references that would lead back to other records."""
    b = PEOPLE.sub("", TRAILER.sub("", b)); b = re.sub(r"(?i)\b(?:patch|reported|suggested|contributed|found|noticed|spotted) by [A-Z][^\n.]{2,60}", "", b); b = re.sub(r"(?im)^\s*(?:PR )?(?:close[sd]?|fix(?:es|ed)?|resolve[sd]?|see|refs?|related(?: to)?|updates?|for|issue):? (?:\[link\]|(?:[\w.-]+/[\w.-]+)?#\d+)[ .,]*$", "", LINKS.sub("[link]", b)); return clean(private(b), n)

# ------------------------------------------------------------------ git: histories read without running anything from them
GITENV = {"PATH": os.environ.get("PATH", ""), "HOME": "/nonexistent", "GIT_TERMINAL_PROMPT": "0", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_HTTP_USER_AGENT": "public-data-client/1.0", "LC_ALL": "C.UTF-8"}
def clone(get, repo, *opts, host="https://github.com/"):
    from ..sources import room
    room(); os.makedirs(get.dir, exist_ok=True); d = "%s/%s" % (get.dir, repo.replace("/", "_")); shutil.rmtree(d, ignore_errors=True)
    subprocess.run(["git", "clone", "-q", "--single-branch", *opts, host + repo + ".git", d], env=GITENV, check=True, timeout=600)
    get.urls.append("%s%s/tree/%s" % (host, repo, subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], env=GITENV, capture_output=True, text=True, check=True).stdout.strip())); return d
def log(d, *opts):
    """Commits, newest first: sha, time, subject, body, and what git prints after the message (names, counts or patch). Never fetches file contents that the clone left out. The oldest commits of a shallow clone have no parent here, so their patch, which would be the whole project, is not printed."""
    p = subprocess.Popen(["git", "-C", d, "-c", "log.showRoot=false", "log", "--no-merges", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames", "--format=%x1e%H%x1f%ct%x1f%s%x1f%b%x1f", *opts], env={**GITENV, "GIT_NO_LAZY_FETCH": "1"}, stdout=subprocess.PIPE); buf = b""
    def one(b):
        z = b.decode("utf-8", "replace").split("\x1f", 4); return (z[0], int(z[1]), z[2], z[3], z[4]) if len(z) == 5 and z[1].isdigit() else None
    while c := p.stdout.read(1 << 20):
        *done, buf = (buf + c).split(b"\x1e")
        for b in done:
            if b and (x := one(b)): yield x
    if buf and (x := one(buf)): yield x
    p.wait()

CONV = re.compile(r"^(feat|fix|docs|refactor|test|build|ci|perf)(?:\(([^)]*)\))?(!)?: +(.+)$")
COPYLEFT = re.compile(r"^(?:datapath(?:-windows)?/|acinclude|kernel/|lib/librte_eal/linuxapp/(?:kni|igb_uio)/|sys/(?:gnu|contrib|cddl)/|gnu/|contrib/|cddl/|crypto/|stand/i386/libfirewire)")     # folders under other licences inside permissive projects
REVERT = re.compile(r"(?i)^\W*(?:\[[^\]]*\] ?)*(?:revert|back ?out|roll ?back|reverted)\b")
R_SHA = re.compile(r"(?i)\brevert(?:s|ed|ing)?:? (?:this )?(?:commits? )?([0-9a-f]{9,40})\b"); R_PR = re.compile(r"(?i)\brevert(?:s|ed)?:? (?:pr )?(?:https://github\.com/)?(?:[\w.-]+/[\w.-]+)?(?:/pull/|#)(\d+)"); R_SUBJ = re.compile(r'(?i)^\W*(?:revert|back ?out|roll ?back):? (?:of )?"(.+)"')
PR = re.compile(r"\(#(\d+)\)\s*$"); PR2 = re.compile(r"(?im)^(?:Pull Request resolved|PR-URL|Pull-Request-Url|Pull Request):? https://github\.com/[\w./-]+/pull/(\d+)")
FIXES = re.compile(r"(?im)^\s*fixes: *\"?([0-9a-f]{8,40})\b"); STABLE = re.compile(r"(?im)^\s*(?:cc:.*(?:stable@dpdk\.org|mesa-stable)|cc: *\"?\d\d\.\d|backport-to:|mfc after:)")
CLOSES = re.compile(r"(?i)\b(?:fix(?:es|ed)?|close[sd]?|resolve[sd]?):? (?:https://github\.com/[\w.-]+/[\w.-]+/issues/|(?:[\w.-]+/[\w.-]+)?#)(\d+)")
def history(get, repo, licence, since, rate, *opts, host="https://github.com/"):
    """One row per commit with what later commits said about it. All commits that a later record names are kept, the others at `rate`."""
    d = clone(get, repo, "--bare", "--filter=blob:none", *opts, host=host); C, sha, pr, sub, fixed = [], {}, {}, {}, defaultdict(list)
    for c, ts, s, b, tail in log(d, "--name-only", "--since=" + since):
        x = {"repo": repo, "licence": licence, "sha": c, "ts": ts, "subject": s, "files": [f for f in tail.strip().split("\n") if f]}; m = PR.search(s) or PR2.search(b); hit = sha.pop(c[:9], None) or (m and pr.pop(m.group(1), None)) or sub.pop(PR.sub("", s).strip().lower(), None)
        if hit and hit[1] >= ts: x["reverted_by"], x["reverted_ts"] = hit
        if c[:8] in fixed: x["fixed_by"], x["fixed_ts"] = fixed[c[:8]][-1]
        if REVERT.search(s) or R_SHA.search(b):
            x["is_revert"] = True; me = (c, ts); t = s + "\n" + b
            for y in R_SHA.findall(t): sha[y[:9]] = me
            q = R_SUBJ.search(s); inner = re.sub(r"\s*\(#\d+\)\s*$", "", q.group(1)).strip().lower() if q else ""
            for y in R_PR.findall(t) + (PR.findall(q.group(1)) if q else []): pr[y] = me
            if inner: sub[inner] = me
        x["fixes"] = [y[:8].lower() for y in FIXES.findall(b)]; x["stable"] = bool(STABLE.search(b)); x["closes"] = list(dict.fromkeys(CLOSES.findall(s + "\n" + b)))[:4]
        for y in x["fixes"]: fixed[y].append((c, ts))
        k = CONV.match(s); x["kind"], x["breaking"] = (k.group(1), bool(k.group(3)) or "BREAKING CHANGE" in b) if k else (None, "BREAKING CHANGE" in b); x["body"] = b; C.append(x) if not any(COPYLEFT.search(f) for f in x["files"]) else None
    by, first, ts0 = defaultdict(list), {}, 1640995200     # commits that close an issue are kept from 2022 on, to be joined with the trackers
    for x in C:
        first[x["sha"][:8]] = x
        for f in x["files"][:12]: by[f].append(x)
    for x in C:
        r = rng("keep", x["sha"]); x["near"] = None
        if len(x["fixes"]) == 1 and (y := first.get(x["fixes"][0])) and y["ts"] < x["ts"]:
            z = {id(w): w for f in x["files"][:12] for w in by[f] if w["ts"] < x["ts"] and w is not y and not w.get("is_revert") and w["subject"] != y["subject"]}.values(); z = sorted(z, key=lambda w: w["sha"])
            if len(z) >= 5: x["near"] = json.dumps([[y["sha"], y["subject"]]] + [[w["sha"], w["subject"]] for w in r.sample(z, min(9, len(z)))])
        if x.get("reverted_by") or x.get("fixed_by") or x["near"] or (x["closes"] and ts0 <= x["ts"] and len(x["files"]) <= 8 and repo != "angular/angular") or r.random() < rate:
            yield {**{k: x.get(k) for k in ("repo", "licence", "sha", "ts", "reverted_by", "reverted_ts", "fixed_by", "fixed_ts", "is_revert", "stable", "closes", "kind", "breaking", "near", "fixes")}, "subject": private(x["subject"]), "body": scrub(x["body"]), "files": x["files"][:10], "n_files": len(x["files"])}
    shutil.rmtree(d, ignore_errors=True)
def histories(get, spec):
    for a in spec: yield from history(get, *a)

@source("git-history-bsd", "software", "PyTorch, Go, Flutter, FreeBSD and DPDK projects", "BSD-2-Clause and BSD-3-Clause, stated per item", "https://opensource.org/license/bsd-3-clause", "https://github.com/pytorch/pytorch", "Commit messages, changed file names and links between commits. Author names and addresses are never kept.")
def _(get): return histories(get, [("pytorch/pytorch", "BSD-3-Clause", "2019-01-01", .12), ("golang/go", "BSD-3-Clause", "2014-01-01", .2), ("flutter/flutter", "BSD-3-Clause", "2017-01-01", .12), ("DPDK/dpdk", "BSD-3-Clause", "2014-01-01", .35), ("freebsd/freebsd-src", "BSD-2-Clause", "2021-06-01", .2, "--shallow-since=2021-06-01")])
@source("git-history-mit", "software", "Angular, Visual Studio Code and Mesa projects", "MIT", "https://opensource.org/license/mit", "https://github.com/angular/angular", "Commit messages, changed file names and links between commits. Author names and addresses are never kept.")
def _(get): yield from histories(get, [("angular/angular", "MIT", "2015-01-01", .8), ("microsoft/vscode", "MIT", "2019-01-01", .08)]); yield from history(get, "mesa/mesa", "MIT", "2016-01-01", .1, host="https://gitlab.freedesktop.org/")
@source("git-history-apache", "software", "LLVM, Open vSwitch, OVN, TensorFlow and Zephyr projects", "Apache-2.0 (LLVM: Apache-2.0 WITH LLVM-exception), stated per item", "https://www.apache.org/licenses/LICENSE-2.0", "https://github.com/llvm/llvm-project", "Commit messages, changed file names and links between commits. Author names and addresses are never kept.")
def _(get): return histories(get, [("llvm/llvm-project", "Apache-2.0 WITH LLVM-exception", "2025-06-01", .1, "--shallow-since=2025-06-01"), ("openvswitch/ovs", "Apache-2.0", "2014-01-01", .3), ("ovn-org/ovn", "Apache-2.0", "2019-09-01", .3), ("zephyrproject-rtos/zephyr", "Apache-2.0", "2024-01-01", .15, "--shallow-since=2024-01-01"), ("tensorflow/tensorflow", "Apache-2.0", "2025-01-01", .15, "--shallow-since=2025-01-01")])

# ------------------------------------------------------------------ small diffs, with the file as it stood before and after
CODE = re.compile(r"\.(?:py|js|jsx|ts|tsx|java|scala|kt|go|rs|c|cc|cpp|h|hpp|rb|php|cs|swift|dart)$"); TESTP = re.compile(r"(?:^|/)(?:[Tt]ests?|__tests__|spec|testing|testdata|e2e|integration-tests?)/|(?:^|/)test_[^/]*$|(?:_test|\.test|\.spec|_spec|_unittest|Test|Tests|TestCase|Spec|IT)\.[a-z]+$")
NUMSTAT = re.compile(r"^(\d+|-)\t(\d+|-)\t(.+)$", re.M)
def diffs(get, repo, licence, since, patch_max=2400):
    """Commits whose whole patch is short, plus the names and counts of the rest of the small ones."""
    d = clone(get, repo, "--bare", "--shallow-since=" + since)
    for c, ts, s, b, tail in log(d, "--numstat", "-p", "-U4", "--since=" + since):
        head, _, patch = tail.partition("diff --git "); f = [(p, int(a) if a != "-" else -1, int(z) if z != "-" else -1) for a, z, p in NUMSTAT.findall(head)]
        if not f or len(f) > 6 or any(a < 0 for _, a, _ in f): continue
        patch = "\n".join(l for l in patch.split("\n")[1:] if not re.match(r"(?:index [0-9a-f]+\.\.|diff --git |similarity|rename |new file mode|deleted file mode|old mode|new mode|\\ No newline)", l)).strip()
        if not patch or len(patch) > patch_max or max(map(len, patch.split("\n"))) > 220: continue
        k = CONV.match(s); yield {"repo": repo, "licence": licence, "sha": c, "ts": ts, "subject": private(s), "body": scrub(b, 700), "kind": k.group(1) if k else None, "files": json.dumps(f), "patch": private_code(patch)}
    shutil.rmtree(d, ignore_errors=True)
def alldiffs(get, spec):
    for a in spec: yield from diffs(get, *a)
@source("git-diffs-bsd", "software", "Django, pandas, scikit-learn, Go, Celery, SymPy and NumPy projects", "BSD-3-Clause", "https://opensource.org/license/bsd-3-clause", "https://github.com/django/django", "Short patches with their commit message. Author names and addresses are never kept.")
def _(get): return alldiffs(get, [(r, "BSD-3-Clause", s) for r, s in (("django/django", "2014-01-01"), ("pandas-dev/pandas", "2020-01-01"), ("scikit-learn/scikit-learn", "2020-01-01"), ("golang/go", "2023-06-01"), ("celery/celery", "2014-01-01"), ("sympy/sympy", "2021-01-01"), ("numpy/numpy", "2021-01-01"))])
@source("git-diffs-mit", "software", "Angular, Rails, Laravel, Vite, Vue, Babel, webpack and Pydantic projects", "MIT", "https://opensource.org/license/mit", "https://github.com/angular/angular", "Short patches with their commit message. Author names and addresses are never kept.")
def _(get): return alldiffs(get, [(r, "MIT", s) for r, s in (("angular/angular", "2023-06-01"), ("rails/rails", "2021-01-01"), ("laravel/framework", "2021-01-01"), ("vitejs/vite", "2020-04-01"), ("vuejs/core", "2020-01-01"), ("babel/babel", "2021-01-01"), ("webpack/webpack", "2021-01-01"), ("pydantic/pydantic", "2020-01-01"), ("nestjs/nest", "2019-01-01"))])
@source("git-diffs-apache", "software", "Apache Kafka, Airflow, Flink, Spark, Home Assistant, etcd and Prometheus projects", "Apache-2.0", "https://www.apache.org/licenses/LICENSE-2.0", "https://github.com/apache/kafka", "Short patches with their commit message. Author names and addresses are never kept.")
def _(get): return alldiffs(get, [(r, "Apache-2.0", s) for r, s in (("apache/kafka", "2020-01-01"), ("apache/airflow", "2024-01-01"), ("apache/flink", "2022-01-01"), ("apache/spark", "2024-06-01"), ("home-assistant/core", "2025-06-01"), ("etcd-io/etcd", "2019-01-01"), ("prometheus/prometheus", "2019-01-01"), ("apache/hbase", "2020-01-01"))])
@source("git-diffs-tests", "software", "Apache Pulsar, Cassandra and Ozone, Kubernetes, Ray and Next.js projects", "Apache-2.0 and MIT, stated per item", "https://www.apache.org/licenses/LICENSE-2.0", "https://github.com/apache/pulsar", "Short patches that touch nothing but tests, with their commit message. Author names and addresses are never kept.")
def _(get):
    for r, l, s in (("apache/pulsar", "Apache-2.0", "2019-01-01"), ("apache/cassandra", "Apache-2.0", "2020-01-01"), ("apache/ozone", "Apache-2.0", "2020-01-01"), ("kubernetes/kubernetes", "Apache-2.0", "2024-01-01"), ("ray-project/ray", "Apache-2.0", "2024-06-01"), ("vercel/next.js", "MIT", "2024-06-01")):
        for x in diffs(get, r, l, s):
            if all(TESTP.search(p) for p, _, _ in json.loads(x["files"])): yield x

# ------------------------------------------------------------------ functions of Python projects, read with ast and never imported
def tree(get, repo, *patterns):
    """The current files that match, without history."""
    d = clone(get, repo, "--depth=1", "--filter=blob:none", "--sparse", "--no-checkout"); subprocess.run(["git", "-C", d, "sparse-checkout", "set", "--no-cone", *patterns], env=GITENV, check=True); subprocess.run(["git", "-C", d, "checkout", "-q"], env=GITENV, check=True, timeout=300)
    for p, _, fs in sorted(os.walk(d)):
        if "/.git" in p: continue
        for f in sorted(fs):
            q = os.path.join(p, f)
            if not os.path.islink(q): yield os.path.relpath(q, d), q
    shutil.rmtree(d, ignore_errors=True)
def read(q, n=2_000_000): return open(q, encoding="utf-8", errors="replace").read(n)
def functions(get, repo, licence, cap=2600):
    n = 0; out = []
    for p, q in tree(get, repo, "*.py"):
        if TESTP.search(p) or re.search(r"(?i)migrations/|vendor|third_party|_pb2|/examples?/|(?:^|/)docs?/|setup\.py", p): continue
        try: src = read(q); t = ast.parse(src)
        except (SyntaxError, ValueError, RecursionError): continue
        L = src.split("\n")
        for cls, f in [(None, x) for x in t.body] + [(c.name, x) for c in t.body if isinstance(c, ast.ClassDef) for x in c.body]:
            if not isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef)): continue
            doc = ast.get_docstring(f); a = f.lineno; z = f.end_lineno
            if not 4 <= z - a <= 45: continue
            body = "\n".join(L[a - 1:z]); e = f.body[0]
            if doc: ls = L[a - 1:e.lineno - 1] + L[e.end_lineno:z]; body = "\n".join(ls)
            body = textwrap.dedent(body)
            if len(body) > 1800 or max(map(len, body.split("\n"))) > 200: continue
            has = "raise " in body or bool(doc) or "return" in body
            if has: out.append({"repo": repo, "licence": licence, "path": p, "line": a, "cls": cls, "name": f.name, "doc": private(clean(doc.split("\n\n")[0], 400)) if doc else None, "code": private_code(body)})
    out.sort(key=lambda x: h("fn", x["repo"], x["path"], x["line"])); yield from out[:cap]
def allfunctions(get, spec):
    for a in spec: yield from functions(get, *a)
@source("python-functions-bsd", "software", "Django, pandas, scikit-learn, NumPy, SciPy, SymPy, NetworkX, Celery, Flask and PyTorch projects", "BSD-3-Clause", "https://opensource.org/license/bsd-3-clause", "https://github.com/django/django")
def _(get): return allfunctions(get, [(r, "BSD-3-Clause") for r in ("django/django", "pandas-dev/pandas", "scikit-learn/scikit-learn", "numpy/numpy", "scipy/scipy", "sympy/sympy", "networkx/networkx", "celery/celery", "pallets/flask", "pallets/werkzeug", "pytorch/pytorch", "dask/dask", "statsmodels/statsmodels")])
@source("python-functions-mit", "software", "SQLAlchemy, Twisted, pip, setuptools, Pydantic, FastAPI, LangChain, pytest and Poetry projects", "MIT", "https://opensource.org/license/mit", "https://github.com/sqlalchemy/sqlalchemy")
def _(get): return allfunctions(get, [(r, "MIT") for r in ("sqlalchemy/sqlalchemy", "twisted/twisted", "pypa/pip", "pypa/setuptools", "pydantic/pydantic", "fastapi/fastapi", "langchain-ai/langchain", "pytest-dev/pytest", "python-poetry/poetry", "psf/black", "plotly/plotly.py", "python/mypy", "conan-io/conan")])
@source("python-functions-apache", "software", "Airflow, Transformers, JAX, Home Assistant, OpenStack Nova and Neutron, Salt, xarray, Tornado and Beam projects", "Apache-2.0", "https://www.apache.org/licenses/LICENSE-2.0", "https://github.com/apache/airflow")
def _(get): return allfunctions(get, [(r, "Apache-2.0") for r in ("apache/airflow", "huggingface/transformers", "jax-ml/jax", "home-assistant/core", "openstack/nova", "openstack/neutron", "openstack/cinder", "saltstack/salt", "pydata/xarray", "tornadoweb/tornado", "apache/beam", "aio-libs/aiohttp", "bokeh/bokeh", "mlflow/mlflow", "ray-project/ray")])

# ------------------------------------------------------------------ log statements of Apache projects written in Java
LOGCALL = re.compile(r"\b(?:LOG|LOGGER|log|logger)\.(trace|debug|info|warn|error)\(\s*(\"(?:[^\"\\]|\\.)*\"(?:\s*\+\s*(?:\"(?:[^\"\\]|\\.)*\"|[\w.()]+))*)", re.S)
@source("java-log-statements", "software", "Apache Hadoop, HBase, Kafka, Flink, Cassandra, ZooKeeper, Hive, Pulsar, NiFi, Camel, Druid and Iceberg projects", "Apache-2.0", "https://www.apache.org/licenses/LICENSE-2.0", "https://github.com/apache/hadoop")
def _(get):
    for repo in ("hadoop", "hbase", "kafka", "flink", "cassandra", "zookeeper", "hive", "pulsar", "nifi", "druid", "iceberg", "ozone", "bookkeeper", "ratis", "helix"):
        out = []
        for p, q in tree(get, "apache/" + repo, "*.java"):
            if TESTP.search(p) or "/test/" in p: continue
            s = read(q); L = s.split("\n")
            for m in LOGCALL.finditer(s):
                i = s.count("\n", 0, m.start()); j = s.count("\n", 0, m.end()); e = j
                while e < len(L) - 1 and not L[e].rstrip().endswith(";") and e < j + 4: e += 1
                t = re.sub(r"\"\s*\+\s*\"", "", m.group(2)); t = re.sub(r"\"\s*\+\s*[\w.()]+\s*(?:\+\s*\")?", "{}", t).strip('"').rstrip('"')
                if len(re.findall(r"[A-Za-z]{2,}", t)) < 3: continue
                ctx = textwrap.dedent("\n".join(L[max(0, i - 10):e + 1])); out.append({"repo": "apache/" + repo, "path": p, "line": i + 1, "level": m.group(1), "message": private(t[:300]), "context": private_code(ctx[:1500]), "call": L[i].strip()[:200]})
        out.sort(key=lambda x: h("log", x["repo"], x["path"], x["line"])); yield from out[:2600]

# ------------------------------------------------------------------ GitLab's database migrations: before or after the deploy
@source("gitlab-migrations", "software", "GitLab (Community Edition, mirror kept by GitLab)", "MIT Expat (files outside ee/, jh/ and doc/)", "https://github.com/gitlabhq/gitlabhq/blob/master/LICENSE", "https://github.com/gitlabhq/gitlabhq")
def _(get):
    seen = set()
    for tag in ("master", "v18.0.0", "v17.0.0", "v16.0.0", "v15.0.0", "v14.0.0", "v13.0.0", "v12.0.0"):
        for p, q in tree_at(get, "gitlabhq/gitlabhq", tag, "/db/migrate/*.rb", "/db/post_migrate/*.rb"):
            n = os.path.basename(p)
            if n in seen: continue
            seen.add(n); yield {"file": n, "phase": p.split("/")[1], "tag": tag, "code": private_code(read(q)[:6000])}
def tree_at(get, repo, ref, *patterns):
    d = clone(get, repo, "--depth=1", "--filter=blob:none", "--sparse", "--no-checkout", "--branch", ref); subprocess.run(["git", "-C", d, "sparse-checkout", "set", "--no-cone", *patterns], env=GITENV, check=True); subprocess.run(["git", "-C", d, "checkout", "-q"], env=GITENV, check=True, timeout=300)
    for p, _, fs in sorted(os.walk(d)):
        if "/.git" not in p:
            for f in sorted(fs): yield os.path.relpath(os.path.join(p, f), d), os.path.join(p, f)
    shutil.rmtree(d, ignore_errors=True)

# ------------------------------------------------------------------ commands, licences, support dates, API models
@source("tldr-pages", "software", "tldr-pages contributors", "CC BY 4.0", "https://github.com/tldr-pages/tldr/blob/main/LICENSE.md", "https://github.com/tldr-pages/tldr")
def _(get):
    z = zipfile.ZipFile(get.file("https://github.com/tldr-pages/tldr/archive/refs/heads/main.zip", "tldr.zip"))
    for n in sorted(z.namelist()):
        m = re.match(r"[^/]+/pages/([\w-]+)/(.+)\.md$", n)
        if not m: continue
        t = z.read(n).decode("utf-8", "replace"); about = " ".join(x for x in re.findall(r"^> (.+)$", t, re.M) if not x.startswith(("More information", "See also", "Note:")))
        for i, (d, c) in enumerate(re.findall(r"^- (.+?):?\n\n`(.+?)`\s*$", t, re.M)): yield {"platform": m.group(1), "page": m.group(2), "about": about, "i": i, "task": d.rstrip(":"), "command": c}
@source("scancode-licence-rules", "software", "AboutCode (ScanCode LicenseDB)", "CC BY 4.0", "https://github.com/aboutcode-org/scancode-toolkit/blob/develop/NOTICE", "https://github.com/aboutcode-org/scancode-toolkit")
def _(get):
    for p, q in tree(get, "aboutcode-org/scancode-toolkit", "/src/licensedcode/data/rules/*", "/src/licensedcode/data/licenses/*"):
        if not p.endswith((".RULE", ".LICENSE")): continue
        s = read(q, 60000); m = re.match(r"---\n(.*?)\n---\n?(.*)$", s, re.S)
        if not m: continue
        y = dict(re.findall(r"^([\w]+): *(.+)$", m.group(1), re.M)); t = re.sub(r"\{\{|\}\}", "", m.group(2)).strip()
        yield {"kind": "licence" if p.endswith(".LICENSE") else "rule", "file": os.path.basename(p), "expression": y.get("license_expression") or y.get("key"), "category": y.get("category"), "name": y.get("name"), "short_name": y.get("short_name"), "spdx": y.get("spdx_license_key"), "type": next((k for k in ("is_license_text", "is_license_notice", "is_license_reference", "is_license_tag", "is_license_intro", "is_license_clue", "is_false_positive") if y.get(k) == "yes"), None), "relevance": y.get("relevance"), "deprecated": y.get("is_deprecated") == "yes", "text": private(t[:4000]), "length": len(t)}
@source("osadl-licence-checklists", "software", "Open Source Automation Development Lab (OSADL) eG", "CC BY 4.0", "https://www.osadl.org/Access-to-raw-data.oss-compliance-raw-data-access.0.html", "https://www.osadl.org/OSADL-Open-Source-License-Checklists.oss-compliance-lists.0.html", "OSADL calls the checklists work in progress and not legal advice.")
def _(get):
    for x in get.json("https://www.osadl.org/fileadmin/checklists/matrixseqexpl.json")["licenses"]:
        for y in x["compatibilities"]: yield {"leading": x["name"], "other": y["name"], "answer": y["compatibility"], "why": y["explanation"]}
@source("endoflife-date", "software", "endoflife.date contributors", "MIT", "https://github.com/endoflife-date/endoflife.date/blob/master/LICENSE", "https://endoflife.date/")
def _(get):
    for p in get.json("https://endoflife.date/api/v1/products/full")["result"]:
        for x in p["releases"]: yield {"product": p["label"], "key": p["name"], "category": p["category"], "cycle": x["name"], "released": x.get("releaseDate"), "eol": x.get("eolFrom"), "is_eol": x.get("isEol"), "lts": x.get("isLts"), "active_until": x.get("eoasFrom"), "extended_until": x.get("eoesFrom"), "latest": (x.get("latest") or {}).get("name"), "latest_date": (x.get("latest") or {}).get("date")}
TAGS = re.compile(r"<[^>]+>")
@source("aws-api-models", "software", "Amazon Web Services (botocore service models)", "Apache-2.0", "https://github.com/boto/botocore/blob/develop/LICENSE.txt", "https://github.com/boto/botocore")
def _(get):
    for p, q in tree(get, "boto/botocore", "/botocore/data/*/*/service-2.json"):
        d = json.load(open(q)); m = d["metadata"]; sv = m.get("serviceFullName"); S = d["shapes"]
        for k, o in d.get("operations", {}).items():
            doc = clean(TAGS.sub(" ", o.get("documentation") or ""), 1200)
            yield {"kind": "operation", "service": sv, "version": p.split("/")[-2], "dir": p.split("/")[-3], "name": k, "doc": doc, "readonly": bool(o.get("readonly")), "idempotent": bool(o.get("idempotent")), "method": o.get("http", {}).get("method"), "status": None, "retryable": None, "inputs": list((S.get((o.get("input") or {}).get("shape")) or {}).get("members", {}))[:14], "traits": any(x.get("readonly") or x.get("idempotent") for x in d["operations"].values())}
        for k, s in S.items():
            if s.get("exception") and (s.get("error") or {}).get("httpStatusCode"): yield {"kind": "error", "service": sv, "version": p.split("/")[-2], "dir": p.split("/")[-3], "name": k, "doc": clean(TAGS.sub(" ", s.get("documentation") or ""), 600), "readonly": None, "idempotent": None, "method": None, "status": s["error"]["httpStatusCode"], "retryable": bool(s.get("retryable")), "inputs": list(s.get("members", {}))[:8], "traits": None}

# ------------------------------------------------------------------ issue trackers, through GitHub's public search interface (10 requests a minute without an account)
def found(get, q, page):
    """One page of GitHub's public search."""
    u = "https://api.github.com/search/issues?" + urllib.parse.urlencode({"q": q, "per_page": 100, "page": page, "sort": "created", "order": "asc"})
    for _try in range(6):
        try: return get.json(u)
        except urllib.error.HTTPError as e:                                   # 403 with this header is the published rate limit, not a block
            if e.code != 403 or e.headers.get("x-ratelimit-remaining") != "0": raise
            time.sleep(max(2, min(90, int(e.headers.get("x-ratelimit-reset", 0)) - time.time() + 1)))
    raise ValueError("rate limit did not clear")
def month(i): y, m = divmod(2026 * 12 + 9 - i, 12); a = datetime.date(y, m + 1, 1); return a, (a + datetime.timedelta(days=32)).replace(day=1) - datetime.timedelta(days=1)     # October 2026 and back
def told(x): return {"number": x["number"], "title": private_report(clean(x["title"], 300)), "body": private_report(LINKS.sub("[link]", clean(re.sub(r"(?s)<!--.*?-->|<details>.*?</details>", "", x["body"] or ""), 2600))), "labels": [l["name"] for l in x["labels"]]}
def issues(get, repo, licence, months, step, pages, extra=""):
    get.pause = 6.6
    for i in range(0, months, step):
        for page in range(1, pages + 1):
            d = found(get, "repo:%s is:issue is:closed created:%s..%s %s" % (repo, *month(i), extra), page)
            for x in d["items"]: yield {"repo": repo, "licence": licence, **told(x), "reason": x["state_reason"], "created": x["created_at"], "closed": x["closed_at"], "comments": x["comments"], "url": x["html_url"]}
            if len(d["items"]) < 100: break
def pulls(get, repo, licence, months=36, step=3, pages=1):
    """Closed pull requests written by people, as many merged as not merged from each month."""
    get.pause = 6.6
    for i in range(0, months, step):
        for how in ("merged", "unmerged"):
            for page in range(1, pages + 1):
                d = found(get, "repo:%s is:pr is:closed is:%s draft:false created:%s..%s" % (repo, how, *month(i)), page)
                for x in d["items"]:
                    if x["user"] and x["user"]["type"] == "User" and not re.search(r"(?i)bot\b|auto|roll", x["user"]["login"]): yield {"repo": repo, "licence": licence, **told(x), "merged": bool(x["pull_request"].get("merged_at")), "found": d["total_count"], "created": x["created_at"], "closed": x["closed_at"], "url": x["html_url"]}
                if len(d["items"]) < 100: break
GH = "https://docs.github.com/en/site-policy/github-terms/github-terms-of-service#6-contributions-under-repository-license"
@source("github-issues-bsd", "software", "Flutter, PyTorch and Go projects", "BSD-3-Clause (content added to a repository is under the repository's licence, GitHub terms D.6)", GH, "https://github.com/flutter/flutter/issues", "Reporter names, handles and addresses are removed.")
def _(get): yield from issues(get, "flutter/flutter", "BSD-3-Clause", 44, 2, 5); yield from issues(get, "pytorch/pytorch", "BSD-3-Clause", 44, 2, 4); yield from issues(get, "golang/go", "BSD-3-Clause", 48, 2, 4)
@source("github-issues-mit", "software", "Visual Studio Code and Rust projects", "MIT (content added to a repository is under the repository's licence, GitHub terms D.6)", GH, "https://github.com/microsoft/vscode/issues", "Reporter names, handles and addresses are removed. Rust is offered under MIT or Apache-2.0.")
def _(get): yield from issues(get, "microsoft/vscode", "MIT", 45, 3, 7); yield from issues(get, "rust-lang/rust", "MIT OR Apache-2.0", 48, 2, 4)
@source("github-issues-apache", "software", "Kubernetes and LLVM projects", "Apache-2.0 (LLVM: Apache-2.0 WITH LLVM-exception; issues are contributions under section 1 of the licence)", "https://www.apache.org/licenses/LICENSE-2.0", "https://github.com/kubernetes/kubernetes/issues", "Reporter names, handles and addresses are removed.")
def _(get): yield from issues(get, "kubernetes/kubernetes", "Apache-2.0", 72, 1, 3); yield from issues(get, "llvm/llvm-project", "Apache-2.0 WITH LLVM-exception", 36, 2, 4)
@source("github-pull-requests", "software", "Visual Studio Code, Flutter, Kubernetes, LLVM, Rust and Home Assistant projects", "MIT, BSD-3-Clause or Apache-2.0, stated per item (content added to a repository is under the repository's licence, GitHub terms D.6)", GH, "https://github.com/flutter/flutter/pulls", "Author names, handles and addresses are removed. Pull requests of bots are left out.")
def _(get):
    for z in (("microsoft/vscode", "MIT"), ("flutter/flutter", "BSD-3-Clause"), ("kubernetes/kubernetes", "Apache-2.0"), ("llvm/llvm-project", "Apache-2.0 WITH LLVM-exception"), ("rust-lang/rust", "MIT OR Apache-2.0"), ("home-assistant/core", "Apache-2.0")): yield from pulls(get, *z)

# ------------------------------------------------------------------ changelogs, code owners and registries
CHANGELOGS = """rollup/rollup vitejs/vite:packages/vite/CHANGELOG.md vuejs/core vuejs/pinia:packages/pinia/CHANGELOG.md axios/axios expressjs/express:History.md expressjs/body-parser:HISTORY.md expressjs/session:HISTORY.md expressjs/compression:HISTORY.md expressjs/morgan:HISTORY.md expressjs/cors:HISTORY.md expressjs/multer jestjs/jest babel/babel moment/moment socketio/socket.io:packages/socket.io/CHANGELOG.md
mochajs/mocha karma-runner/karma conventional-changelog/commitlint lerna/lerna ionic-team/ionic-framework angular/angular angular/angular-cli angular/components typescript-eslint/typescript-eslint eslint/eslint jsx-eslint/eslint-plugin-react import-js/eslint-plugin-import apollographql/apollo-client apollographql/apollo-server:packages/server/CHANGELOG.md remix-run/react-router:packages/react-router/CHANGELOG.md sveltejs/svelte:packages/svelte/CHANGELOG.md sveltejs/kit:packages/kit/CHANGELOG.md withastro/astro:packages/astro/CHANGELOG.md changesets/changesets:packages/cli/CHANGELOG.md
puppeteer/puppeteer:packages/puppeteer/CHANGELOG.md googleapis/nodejs-storage googleapis/google-auth-library-nodejs googleapis/gaxios googleapis/nodejs-pubsub googleapis/nodejs-bigquery googleapis/nodejs-spanner googleapis/nodejs-firestore googleapis/nodejs-logging googleapis/python-storage googleapis/python-bigquery googleapis/python-pubsub googleapis/python-spanner googleapis/python-firestore googleapis/python-logging googleapis/google-auth-library-python googleapis/python-api-core googleapis/java-storage googleapis/java-bigquery googleapis/java-spanner googleapis/java-pubsub googleapis/java-firestore googleapis/java-logging googleapis/release-please googleapis/google-api-python-client googleapis/google-cloud-go:storage/CHANGES.md googleapis/google-cloud-go:bigquery/CHANGES.md googleapis/google-cloud-go:pubsub/CHANGES.md googleapis/google-cloud-go:spanner/CHANGES.md googleapis/google-cloud-go:firestore/CHANGES.md
aws/aws-sdk-js-v3 psf/black:CHANGES.md pydantic/pydantic:HISTORY.md tokio-rs/tokio:tokio/CHANGELOG.md clap-rs/clap hyperium/hyper rust-lang/regex time-rs/time rust-lang/rust-bindgen uber-go/zap gin-gonic/gin sirupsen/logrus prometheus/prometheus prometheus/client_golang labstack/echo open-telemetry/opentelemetry-go open-telemetry/opentelemetry-java open-telemetry/opentelemetry-python rubocop/rubocop puma/puma:History.md heartcombo/devise teamcapybara/capybara:History.md thoughtbot/factory_bot:NEWS.md thoughtbot/shoulda-matchers rack/rack jekyll/jekyll:History.markdown CocoaPods/CocoaPods carrierwaveuploader/carrierwave doorkeeper-gem/doorkeeper varvet/pundit kaminari/kaminari ruby-grape/grape
guzzle/guzzle Seldaek/monolog nikic/PHP-Parser composer/composer thephpleague/commonmark briannesbitt/Carbon square/okhttp square/retrofit square/moshi square/okio Alamofire/Alamofire square/leakcanary google/gson redis/node-redis winstonjs/winston handlebars-lang/handlebars.js:release-notes.md stylelint/stylelint postcss/postcss postcss/autoprefixer less/less.js sass/dart-sass highlightjs/highlight.js:CHANGES.md markedjs/marked date-fns/date-fns ReactiveX/rxjs facebook/react facebook/docusaurus mui/material-ui ant-design/ant-design:CHANGELOG.en-US.md element-plus/element-plus:CHANGELOG.en-US.md videojs/video.js knex/knex mongodb/node-mongodb-native:HISTORY.md Automattic/mongoose
fluent/fluentd grpc-ecosystem/grpc-gateway go-redis/redis encode/starlette encode/httpx Textualize/rich Textualize/textual python-poetry/poetry pre-commit/pre-commit ktorio/ktor cashapp/sqldelight coil-kt/coil realm/SwiftLint nicklockwood/SwiftFormat pnpm/pnpm:pnpm/CHANGELOG.md nodejs/undici auth0/node-jsonwebtoken auth0/auth0.js auth0/express-jwt auth0/java-jwt auth0/nextjs-auth0 auth0/auth0-react stripe/stripe-node stripe/stripe-python stripe/stripe-ruby stripe/stripe-go stripe/stripe-java stripe/stripe-php
launchdarkly/js-client-sdk contentful/contentful.js algolia/algoliasearch-client-javascript cloudinary/cloudinary_npm maplibre/maplibre-gl-js Leaflet/Leaflet plotly/plotly.js plotly/plotly.py """
VER = re.compile(r"(?m)^(?:#{1,4} *(?:\[?(?:[@\w./-]+@)?(?:Version |Release |version |v)?|<[^>]+>)|(?:Version |v))\[?v?(\d+\.\d+(?:\.\d+)?)((?:-|\.?(?:rc|beta|alpha|pre|a|b)\.?\d*)[\w.-]*)?\]?(?=[\s:(,<\]/]|$).*$|^(\d+\.\d+\.\d+)((?:-|rc|beta|alpha)[\w.-]*)? ?(?:/ ?|\()?.*\n[=\-]{3,}$")
def licence_of(get, repo):
    """The licence named in the repository's own licence file, or None if it is not a permissive one."""
    for n in ("LICENSE", "LICENSE.md", "LICENSE.txt", "license", "LICENSE.MIT", "LICENSE-MIT", "LICENCE", "License.txt", "COPYING", "MIT-LICENSE", "license.md", "LICENSE.markdown"):
        try: t = re.sub(r"\s+", " ", get.text("https://raw.githubusercontent.com/%s/HEAD/%s" % (repo, n)))[:4000]
        except urllib.error.HTTPError as e:
            if e.code == 404: continue
            raise
        if re.search(r"(?i)gnu |mozilla public|business source|elastic license|server side|commons clause|functional source", t): return None
        if "Apache License" in t: return "Apache-2.0"
        if re.search(r"(?i)permission is hereby granted, free of charge", t): return "MIT"
        if re.search(r"(?i)redistribution and use in source and binary forms", t): return "BSD-3-Clause" if re.search(r"(?i)neither the name|names? of", t) else "BSD-2-Clause"
        if re.search(r"(?i)permission to use, copy, modify, and/or distribute|permission to use, copy, modify, and distribute", t): return "ISC"
        return None
    return None
MONTH = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}
def released(head, body):
    """The day of a release, from its heading or from a line of its own right below it: 2026-10-30, 2026/10/30, October 30th, 2026 or 30 October 2026. None if the changelog gives no full date."""
    own = [l for l in body.split("\n") if l.strip()][:2]; own = [l for l in own if len(l.strip()) <= 60 and re.match(r"(?i)[\W_]*(?:(?:released?|published|date)(?![a-z]).*|(?:\d|(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\b).{0,24})$", l)]
    for l in [head] + own:
        for a, b, c in [(m.group(1), m.group(2), m.group(3)) for m in re.finditer(r"(?<![\d.])(20\d\d|199\d)([-/])(\d\d?)\2(\d\d?)(?![\d.]*\d)", l) for m in [re.match(r"(\d+)\D(\d+)\D(\d+)", m.group())]] + [(m.group(3), MONTH[m.group(1)[:3].lower()], m.group(2)) for m in re.finditer(r"(?i)(?<![a-z])((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*)\.? (\d\d?)(?:st|nd|rd|th)?,? (\d{4})(?!\d)", l)] + [(m.group(3), MONTH[m.group(2)[:3].lower()], m.group(1)) for m in re.finditer(r"(?i)(?<![\d.])(\d\d?)(?:st|nd|rd|th)? (?:of )?((?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*)\.?,? (\d{4})(?!\d)", l)]:
            try: return datetime.date(int(a), int(b), int(c)).isoformat()
            except ValueError: pass
    return None
@source("project-changelogs", "software", "About 130 open-source projects, named per item", "MIT, Apache-2.0, BSD or ISC, read from each project's licence file and stated per item", "https://opensource.org/licenses", "https://github.com/angular/angular/blob/main/CHANGELOG.md")
def _(get):
    lic = {}
    for z in CHANGELOGS.split():
        repo, _, path = z.partition(":"); path = path or "CHANGELOG.md"
        if repo not in lic: lic[repo] = licence_of(get, repo)
        if not lic[repo]: continue
        try: t = get.text("https://raw.githubusercontent.com/%s/HEAD/%s" % (repo, path))
        except urllib.error.HTTPError as e:
            if e.code == 404: continue
            raise
        M = list(VER.finditer(t)); seen = set()
        for i, m in enumerate(M):
            v, pre = m.group(1) or m.group(3), m.group(2) or m.group(4); v = v if v.count(".") == 2 else v + ".0"
            if pre or v in seen: continue
            seen.add(v); yield {"repo": repo, "path": path, "licence": lic[repo], "version": v, "date": released(m.group(), t[m.end():m.end() + 400]), "body": unlinked(private(t[m.end():M[i + 1].start() if i + 1 < len(M) else m.end() + 6000][:7000]))[:5000]}

OWN = [("DataDog/datadog-agent", ".github/CODEOWNERS"), ("DataDog/integrations-core", ".github/CODEOWNERS"), ("backstage/backstage", ".github/CODEOWNERS"), ("cloudflare/workers-sdk", "CODEOWNERS"), ("microsoft/fluentui", ".github/CODEOWNERS"), ("vercel/next.js", ".github/CODEOWNERS"), ("DataDog/dd-trace-py", ".github/CODEOWNERS"), ("DataDog/dd-trace-js", "CODEOWNERS"), ("DataDog/dd-trace-java", ".github/CODEOWNERS"), ("DataDog/dd-trace-go", ".github/CODEOWNERS"), ("open-telemetry/opentelemetry-collector-contrib", ".github/CODEOWNERS"), ("open-telemetry/opentelemetry-java-instrumentation", ".github/CODEOWNERS"), ("Azure/azure-cli", ".github/CODEOWNERS"), ("aws-amplify/amplify-js", ".github/CODEOWNERS"), ("MetaMask/core", ".github/CODEOWNERS"), ("streamlit/streamlit", ".github/CODEOWNERS"), ("getsentry/sentry-python", ".github/CODEOWNERS"), ("dagster-io/dagster", ".github/CODEOWNERS"), ("tensorflow/tfx", ".github/CODEOWNERS"), ("Shopify/polaris", ".github/CODEOWNERS"), ("tikv/pd", ".github/CODEOWNERS"), ("rapidsai/cudf", ".github/CODEOWNERS"), ("rapidsai/cuml", ".github/CODEOWNERS"), ("NVIDIA/TensorRT", ".github/CODEOWNERS"), ("flyteorg/flyte", "CODEOWNERS"), ("tensorflow/tensorflow", "CODEOWNERS"), ("dotnet/aspnetcore", ".github/CODEOWNERS"), ("dotnet/sdk", "CODEOWNERS"), ("dotnet/roslyn", ".github/CODEOWNERS"), ("microsoft/vscode", ".github/CODEOWNERS"), ("kedro-org/kedro", ".github/CODEOWNERS"), ("magma/magma", "CODEOWNERS"), ("DataDog/documentation", ".github/CODEOWNERS"), ("DataDog/system-tests", ".github/CODEOWNERS"), ("envoyproxy/envoy", "CODEOWNERS"), ("pytorch/pytorch", "CODEOWNERS"), ("", ""), ("NixOS/nixpkgs", "ci/OWNERS"), ("", "")]
@source("code-owner-files", "software", "Open-source projects with a CODEOWNERS file, named per item", "MIT, Apache-2.0 or BSD, read from each project's licence file and stated per item", "https://opensource.org/licenses", "https://github.com/DataDog/datadog-agent/blob/main/.github/CODEOWNERS", "Rules that name a person instead of a team are left out.")
def _(get):
    for repo, path in OWN:
        lic = licence_of(get, repo)
        if not lic: continue
        try: t = get.text("https://raw.githubusercontent.com/%s/HEAD/%s" % (repo, path))
        except urllib.error.HTTPError as e:
            if e.code == 404: continue
            raise
        R = []
        for l in t.split("\n"):
            z = l.split("#")[0].split()
            if len(z) >= 2 and all(re.fullmatch(r"@[\w.-]+/[\w.-]+", o) for o in z[1:]) and not re.search(r"[\[\]!\\]", z[0]): R.append([z[0], z[1:]])
        if len(R) < 8: continue
        d = clone(get, repo, "--bare", "--depth=1", "--filter=blob:none"); F = subprocess.run(["git", "-C", d, "ls-tree", "-r", "--name-only", "HEAD"], env=GITENV, capture_output=True, text=True, check=True).stdout.strip().split("\n"); shutil.rmtree(d, ignore_errors=True)
        F = sorted(F, key=lambda f: h("own", repo, f))[:5000]; yield {"repo": repo, "licence": lic, "path": path, "rules": json.dumps(R), "files": F}

IANA = "https://www.iana.org/help/licensing-terms"
@source("iana-port-registry", "software", "Internet Assigned Numbers Authority (IANA)", "CC0 1.0", IANA, "https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml", "Names of assignees and contacts are not kept.")
def _(get):
    import csv
    for x in csv.DictReader(io.StringIO(get.text("https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.csv"))):
        if x["Service Name"] and x["Port Number"].isdigit() and x["Transport Protocol"] in ("tcp", "udp") and x["Description"]: yield {"service": x["Service Name"], "port": int(x["Port Number"]), "protocol": x["Transport Protocol"], "about": x["Description"][:120]}
@source("iana-time-zone-database", "software", "Internet Assigned Numbers Authority (IANA)", "Public domain", "https://data.iana.org/time-zones/tzdb/LICENSE", "https://www.iana.org/time-zones")
def _(get):
    for l in get.text("https://data.iana.org/time-zones/tzdb/zone1970.tab").split("\n"):
        z = l.split("\t")
        if not l.startswith("#") and len(z) >= 3: yield {"countries": z[0], "zone": z[2], "note": z[3] if len(z) > 3 else None}

# ================================================================== FAMILIES
HIST = ["git-history-bsd", "git-history-mit", "git-history-apache"]; DIFF = ["git-diffs-bsd", "git-diffs-mit", "git-diffs-apache"]; PYF = ["python-functions-bsd", "python-functions-mit", "python-functions-apache"]; ISS = ["github-issues-bsd", "github-issues-mit", "github-issues-apache"]
def many(keys, where="true", cols="*"):
    """Rows of several sources. Commits whose diff shows a list of people (code owners, reviewers, maintainers, teams, authors, credits) are left out."""
    crew = lambda k: r""" where not regexp_matches(files, '(?:OWNERS|MAINTAINERS|AUTHORS|CONTRIBUTORS|CREDITS|THANKS|GOVERNANCE|INTHEWILD|[.]mailmap|pullapprove|internals/(?:team|roles|organization)|_team[.]rst|contributors)') and not regexp_matches(patch, '(?im)emeritus|avatars?[.]github|^.?[-* ]*[*][*][^*]+[*][*] <?\[address\]|^[-+].*code_?owners|^ .*(?:maintainers|committers)\b *$|\[@[\w-]+\]\(|\[\[?@[\w-]+\]?\]|[A-Z][\w.-]+ [-(]*[(]?@[\w-]+[)]$|GitHub: @|@[\w-]+, @[\w-]+, @[\w-]+')""" if k.startswith("git-diffs") else ""
    return rows("select * from (%s) where %s" % (" union all by name ".join("select %s from {%s}%s" % (cols, k, crew(k)) for k in keys), where))
def commit_url(repo, sha): return ("https://gitlab.freedesktop.org/%s/-/commit/%s" if repo == "mesa/mesa" else "https://github.com/%s/commit/%s") % (repo, sha)
@functools.lru_cache(1 << 18)
def subject(s): return nameless(re.sub(r"\s*\((?:[\w.-]+/[\w.-]+)?#\d+\)", "", CODE_EMAIL.sub("[address]", s) if "@" in s else s).strip())
def roster(s):
    """A commit that only changes the list of a project's people: every name in it."""
    def one(m):
        v = START.match(m.group() + " "); v = v.group() if v else ""; n = m.group()[len(v):]; return m.group() if set(re.split(r"[ -]", n)) & NOTNAMES or len(n.split()) < 2 else v + "[name]"
    return re.sub(r"\b" + NAME, one, s)
def body(x, n): return clean(nameless(x["body"] or ""), n)
NOTNAMES = set("""Active Adaptive Admin Adobe Advanced Aladdin Amazon Amplify Angular Apache Apollo Apple Application Artifex Aruba Atlassian Atmel Auto Azure Bazel's Big Book Bosch Breeze Broadcom Bundling Cambridge Canonical Canvaskit Capacity Carnegie Chained Cisco Claude Cloud Closure Code Cold Compute Computing Copilot Corporation Covered Creative Cubiware Dask Data Davinci Deploying Design Devil Docker Dynamic Ecma Edge Egothor Elexa Encrypt End Engine Environment Factory Firewall Fish Flex Flutter Font Free Gamma Genode Google Gradient Guava Histogram Home Http Idasen Inbox Inc Indiana Initial Input Integrity Intel Intel's Interactive Issue Japan Kafka Kanji Kernel Koren Kreative Kubernetes Kx Legacy Licensee Licensor's Linux Llama Local Los Manipulating Marvell Mass Media Mere Mesh Metro Microchip Microsoft Minimum Mobile Model Natural Network New Nexar Open Opera Oracle Original Pivotal Pod Prefix Princeton Product Project Pull Queue React Red Release Rendered Resilience Retentioneering Routing Run Saarbruecken Security Semantic Serializing Server Service Signal Silicon Single Sleepycat Snap Snyk Software Solarflare Spanner Strange Studio Sun Swift System Tanuki Tensor Test Testing The Time Trend Tsinghua Two Unicode United University Unity Upper Use Vanderbilt Visual Vodafone Web Wind Windows Workload Write Yale Yet Your Zend Zope""".split())
BYNAME = re.compile(r"\b((?:[Bb]y|[Ff]rom|[Tt]hanks to|h/t|[Aa]uthors?:?) )([A-Z][a-zà-ÿ'-]+(?: (?:[A-Z]\.|(?:de|van|von|der|la) [A-Z][a-zà-ÿ'-]+|[A-Z][a-zà-ÿ'-]+)){1,3})")
def unnamed(s): return BYNAME.sub(lambda m: m.group(0) if set(re.split(r"[ -]", m.group(2))) & NOTNAMES else m.group(1) + "[name]", s)     # people whom running text names
def pname(repo): return {"home-assistant/core": "home-assistant", "MetaMask/core": "metamask", "laravel/framework": "laravel", "sveltejs/kit": "sveltekit", "microsoft/vscode": "vscode", "vuejs/core": "vue", "expressjs/session": "express-session", "expressjs/compression": "express-compression", "expressjs/cors": "express-cors", "angular/components": "angular-components", "DataDog/documentation": "datadog-documentation", "DataDog/integrations-core": "datadog-integrations", "DataDog/system-tests": "datadog-system-tests", "tikv/pd": "tikv-pd", "rust-lang/regex": "rust-regex", "googleapis/python-storage": "google-cloud-python-storage", "googleapis/python-bigquery": "google-cloud-python-bigquery", "googleapis/python-pubsub": "google-cloud-python-pubsub", "googleapis/python-spanner": "google-cloud-python-spanner", "openstack/nova": "openstack-nova", "openstack/neutron": "openstack-neutron", "openstack/cinder": "openstack-cinder"}.get(repo, repo.split("/")[1])
def family(*a, natural=None, **kw):
    """The shares of the answers in the source, where the rule below takes a sample. They are passed on only if the shared code has a place for them."""
    return core.family(*a, **({"natural": natural} if natural and "natural" in core.Family.__dataclass_fields__ else {}), **kw)
def Cand(group, state, label, options=None, source_id="", url="", evidence=None, doc="", date=""):
    """An item. The date is passed on only if the shared code has a place for it."""
    if evidence and ("project" in evidence or "licence_key" in evidence): state = unnamed(state)
    return core.Cand(group, state, label, options, source_id, url, evidence or {}, doc, **({"date": utc(date)} if "date" in core.Cand.__dataclass_fields__ else {}))
def utc(d):
    """The date in UTC, whatever the time zone of the machine."""
    return (d.astimezone(datetime.timezone.utc) if isinstance(d, datetime.datetime) and d.tzinfo else d).isoformat()[:10] if isinstance(d, (datetime.date, datetime.datetime)) else str(d or "")[:10]
def day(x): return datetime.datetime.fromtimestamp(x["ts"], datetime.timezone.utc).date().isoformat()     # the day of the commit, also where a later commit settles the answer: the date must not tell the two answers apart
def year(ts): return datetime.datetime.fromtimestamp(ts, datetime.timezone.utc).year
def proof(x, **kw): return {"project": x["repo"], "licence": x["licence"], "commit": x["sha"], **kw}
def message(x, n=900):
    f = x["files"]; x = {**x, "subject": roster(x["subject"]), "body": roster(x["body"] or "")} if f and all(CREW_FILE.search(p) for p in f) else x; return "Project: %s\nSubject: %s\n%sFiles changed: %d\n%s" % (pname(x["repo"]), subject(x["subject"]), "Message: %s\n" % body(x, n) if x["body"] else "", x["n_files"], "\n".join("  " + p for p in f) + ("\n  and %d more" % (x["n_files"] - len(f)) if x["n_files"] > len(f) else ""))
def even(xs, cell, label, seed):
    """The same number of both answers in every cell (project and year), so that neither gives the answer away."""
    by = defaultdict(lambda: ([], []))
    for x in xs: by[cell(x)][bool(label(x))].append(x)
    for c, (a, b) in sorted(by.items(), key=str):
        n = min(len(a), len(b)); s = lambda z: sorted(z, key=lambda x: h(seed, x["sha"]))[:n]; yield from s(a); yield from s(b)
SNAP = 1798588800     # 30 December 2026, the day the histories were read

# ------------------------------------------------------------------ code review and change risk
# Natural shares of the first families: every commit that a later record names was kept when the histories were read, the others at a known rate; each of these counts as one over its rate.
@family("commit_later_reverted", "code-review", "noul", "later_record", "forecast", "Was this change later reverted by the project?", {"yes": "Yes: a later commit took it out again.", "no": "No: it stayed in."},
        "Links in the project's own history: a later commit says that it reverts this one, by commit id, pull request number or quoted title, within a year. Commits without such a link count as kept. Both answers are equally common within each project and year. Pull request numbers, links and names are withheld.", HIST, balance=1.0, cap=16000, natural={"yes": .019, "no": .981}, decision="Decide which changes need a second look before they are merged")
def _():
    X = [x for x in many(HIST, "is_revert is null and n_files>0 and length(subject)>14") if x["ts"] < SNAP - 120 * 86400 and not (x["reverted_ts"] and x["reverted_ts"] - x["ts"] > 366 * 86400)]
    for x in even(X, lambda x: (x["repo"], year(x["ts"])), lambda x: x["reverted_by"], "rev"):
        yield Cand("%s:%s" % (x["repo"], subject(x["subject"]).lower()), message(x), "yes" if x["reverted_by"] else "no", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, reverted_by=x["reverted_by"], days=round((x["reverted_ts"] - x["ts"]) / 86400, 1) if x["reverted_by"] else None), x["repo"] + "@" + x["sha"], day(x))

FX = ("DPDK/dpdk", "mesa/mesa", "openvswitch/ovs", "ovn-org/ovn")
@family("commit_introduced_bug", "code-review", "noul", "later_record", "forecast", "Did a later commit name this change as the one that introduced a bug?", {"yes": "Yes: a later fix names it as the cause.", "no": "No later fix names it."},
        "`Fixes:` trailers of later commits. DPDK, Mesa, Open vSwitch and OVN ask authors to name the commit that introduced the bug they repair. Both answers are equally common within each project and year. A bug that nobody has found or named counts as no.", HIST, balance=1.0, cap=16000, natural={"yes": .096, "no": .904}, decision="Decide how much testing a change needs")
def _():
    X = [x for x in many(HIST, "is_revert is null and n_files>0 and length(subject)>14 and repo in %s" % (FX,)) if x["ts"] < SNAP - 540 * 86400]
    for x in even(X, lambda x: (x["repo"], year(x["ts"])), lambda x: x["fixed_by"], "fix"):
        yield Cand("%s:%s" % (x["repo"], x["subject"].lower()), message(x), "yes" if x["fixed_by"] else "no", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, fixed_by=x["fixed_by"]), x["repo"] + "@" + x["sha"], day(x))

KIND = {"feat": "Feature: adds something users can do", "fix": "Fix: repairs wrong behaviour", "docs": "Documentation only", "refactor": "Refactoring: restructures code without changing behaviour", "test": "Tests only", "build": "Build, dependencies or continuous integration", "perf": "Performance: makes something faster or smaller"}
@family("commit_change_type", "code-review", "choice", "publisher_field", "classify", "Which type did the author give this change?", KIND,
        "The type prefix of the commit's subject under the Conventional Commits rule (feat, fix, docs, refactor, test, build or ci, perf). The prefix is removed from the text shown.", ["git-history-mit", "git-diffs-mit"], cap=16000, decision="Sort changes for the changelog and the next version number")
def _():
    seen = set()
    for x in itertools.chain(many(["git-history-mit"], "kind is not null"), many(["git-diffs-mit"], "kind is not null")):
        if x["sha"] in seen: continue
        seen.add(x["sha"]); m = CONV.match(x["subject"]); f = x["files"]
        if isinstance(f, str): f = [p for p, _, _ in json.loads(f)]
        s = subject(m.group(4))
        if len(s) < 12 or re.match(r"(?i)(?:update|bump|lock|pin|renovate|upgrade)\b.*(?:dependenc|to v?\d|digest|lock ?file|rules_|action|monorepo)|release|cut ", s) or REVERT.search(s): continue
        x = {**x, "subject": s, "files": f, "n_files": x.get("n_files") or len(f)}
        yield Cand(x["repo"] + ":" + x["sha"], (("Area: %s\n" % m.group(2)) if m.group(2) else "") + message(x, 600), {"ci": "build"}.get(m.group(1), m.group(1)), None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, type=m.group(1)), x["repo"] + "@" + x["sha"], day(x))

@family("fix_belongs_on_stable", "code-review", "noul", "publisher_field", "classify", "Did the author mark this change to be carried back to the stable release branches?", {"yes": "Yes: marked for the stable branches.", "no": "No: for the next release only."},
        "The author's own trailer: `Cc: stable@dpdk.org` in DPDK, `Cc: mesa-stable` or a release number in Mesa, `MFC after:` in FreeBSD. All trailers are removed from the text shown. Both answers are equally common within each project and year.", HIST, balance=1.0, cap=16000, natural={"yes": .158, "no": .842}, decision="Pick the fixes that go into a maintenance release")
def _():
    X = [x for x in many(HIST, "is_revert is null and n_files>0 and repo in ('DPDK/dpdk','mesa/mesa','freebsd/freebsd-src')") if not re.search(r"(?i)\bMFC\b|\bstable\b|backport|\bLTS\b", x["subject"] + " " + (x["body"] or "")) and not (x["repo"] == "mesa/mesa" and x["fixes"] and not x["stable"])]     # Mesa takes every commit with a Fixes line without a further mark
    for x in even(X, lambda x: (x["repo"], year(x["ts"])), lambda x: x["stable"], "stb"):
        yield Cand("%s:%s" % (x["repo"], x["subject"].lower()), message(x), "yes" if x["stable"] else "no", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, marked=x["stable"]), x["repo"] + "@" + x["sha"], day(x))

# ------------------------------------------------------------------ patches
def hunks(patch):
    """[(path, header, [lines])] of a unified diff."""
    out, path = [], ""
    for l in patch.split("\n"):
        if l.startswith("--- "): old = l[6:] if l.startswith("--- a/") else ""
        elif l.startswith("+++ "): path = l[6:] if l.startswith("+++ b/") else old
        elif l.startswith("@@"): out.append((path, l, []))
        elif out and l[:1] in " +-": out[-1][2].append(l)
        elif out and l == "": out[-1][2].append(" ")
    return out
def backwards(patch):
    out, m, p = [], [], []
    def flush(): out.extend(["-" + l[1:] for l in p] + ["+" + l[1:] for l in m]); m.clear(); p.clear()
    for l in patch.split("\n"):
        if l.startswith(("--- ", "+++ ")): flush(); out.append(l)
        elif l.startswith("-"): m.append(l)
        elif l.startswith("+"): p.append(l)
        else: flush(); out.append(l)
    flush(); return "\n".join(out)
def tidy(patch): return re.sub(r"(?m)^(?:--- a/.*|--- /dev/null)\n\+\+\+ (?:b/)?", "FILE ", re.sub(r"""(["'])@[A-Za-z\d][\w-]*\1(?=[ ,\]]|$)""", r"\1@user\1", patch, flags=re.M) if re.search(r"(?i)code_?owners", patch) else patch)
WEAK = re.compile(r"(?i)^(?:update|bump|release|merge|fix(?:ed)? (?:typo|lint|test|build|ci)|cleanup|minor|wip|chore|version|prepar)\b[^a-z]*\S*$|^v?\d")
@family("diff_matches_message", "code-review", "noul", "injected_error", "verify", "Does this diff do what its commit message says?", {"yes": "Yes: the diff makes the change that the message describes.", "no": "No: the message describes another change, or the diff does the opposite."},
        "Real commits. In half of the items code replaces the message by that of another commit to the same file or folder, or turns the diff around so that it undoes the change.", DIFF, balance=1.0, cap=12000, decision="Check a commit before approving it")
def _():
    X = [x for x in many(DIFF) if len(subject(x["subject"]).split()) >= 4 and not WEAK.search(subject(x["subject"])) and not REVERT.search(x["subject"])]; by = defaultdict(list)
    for x in X:
        x["f"] = json.loads(x["files"])
        for p, _, _ in x["f"]: by[x["repo"], p].append(x); by[x["repo"], os.path.dirname(p) + "/"].append(x)
    for x in X:
        r = rng("dm", x["sha"])
        if r.random() < .6: continue
        s, b, patch, e = subject(x["subject"]), body(x, 350), x["patch"], {}
        if r.random() < .5:
            a = sum(z[1] for z in x["f"]); d = sum(z[2] for z in x["f"])
            if a == d and r.random() < .5: patch = backwards(patch); e = {"error": "diff_reversed"}
            else:
                q = r.choice(x["f"])[0]; near = [y for y in by[x["repo"], q] if y is not x] or by[x["repo"], os.path.dirname(q) + "/"]; near = near if len(near) <= 25 else r.sample(near, 25); pool = {y["sha"]: y for y in near if y is not x and subject(y["subject"]) != s}
                pool = [y for y in pool.values() if alike(y["subject"], s) < .34 and not (set(y["patch"].split("\n")) & {l for l in patch.split("\n") if l[:1] in "+-" and len(l) > 25 and not l.startswith(("---", "+++"))})]
                if not pool: continue
                y = r.choice(sorted(pool, key=lambda y: y["sha"])); s, b = subject(y["subject"]), body(y, 350); e = {"error": "message_of_another_commit", "message_from": y["sha"], "true_subject": subject(x["subject"])}
        yield Cand(x["repo"] + ":" + x["sha"], "Project: %s\nCOMMIT MESSAGE\n%s%s\n\nDIFF\n%s" % (pname(x["repo"]), s, "\n" + b if b else "", tidy(patch)), "no" if e else "yes", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, **e), x["repo"] + "@" + x["sha"], day(x))

BUG = re.compile(r"(?i)\b(?:fix(?:e[sd])?|bug|crash|wrong|incorrect|regress|broken|off.by.one|race|leak|overflow|deadlock|npe|null pointer|correct(?:ly)?)\b"); NOTBUG = re.compile(r"(?i)typo|lint|docs?\b|comment|spell|descri|wording|format|style|warning|flak|test|type.?hint|typing|mypy|docstring|eslint|checkstyle|rename|refactor|clean.?up|version|changelog|translation|grammar|deprecat")
COMMENT = re.compile(r"^\s*(?:#|//|\*|/\*|\"\"\"|$)")
def codeless(l): return not re.search(r"[=(){}\[\];<>&|+]|:\s*$|,\s*$|\b(?:return|raise|throw|break|continue|pass|end|else|yield|await|not|null|nil|None|true|false)\b|[\w]\.[a-z_]\w*|['\"]|::|(?:^|\s):[a-z_]+\b(?!:)|^\s*(?:when\s|class \w)|^\s*(?:declare |export )?(?:const )?\w+\??: [\w. ]+;?$", re.sub(r"https?://\S+", "", COMMENT_END.sub("", l)))     # a line of prose in a docstring, or a link
COMMENT_END = re.compile(r"\s(?://|#) .*$")
def small_fixes(k=3):
    """Bug fixes that change at most k lines of one source file, in one place -> (row, path, lines before, lines after)."""
    for x in many(DIFF):
        s = subject(x["subject"])
        if not (BUG.search(s) or x["kind"] == "fix") or NOTBUG.search(s): continue
        z = [g for g in hunks(x["patch"]) if CODE.search(g[0]) and not TESTP.search(g[0])]
        if len(z) != 1: continue
        p, _, L = z[0]; m = [l for l in L if l[0] == "-"]; a = [l for l in L if l[0] == "+"]
        if not (1 <= len(m) <= k and 1 <= len(a) <= k) or all(COMMENT.match(l[1:]) for l in m + a) or re.sub(r"\s", "", "".join(l[1:] for l in m)) == re.sub(r"\s", "", "".join(l[1:] for l in a)) or len(L) < 7: continue
        if all(re.match(r"\s*(?:import|from|use|using|require|package)\b", l[1:]) for l in m + a) or all(codeless(l[1:]) or COMMENT.match(l[1:]) for l in m + a): continue
        yield x, p, textwrap.dedent("\n".join(l[1:] for l in L if l[0] != "+")), textwrap.dedent("\n".join(l[1:] for l in L if l[0] != "-"))
@family("which_version_is_fixed", "code-review", "choice", "later_record", "verify", "The project's maintainers replaced one of these versions by the other to repair a bug. Which one is the repaired version?", {"A": "Version A", "B": "Version B"},
        "The order of the two versions in the project's history: the commit is described by its author as a fix and changes at most three lines. The description is withheld. The longer version is the right one in half of the items where the lengths differ.", DIFF, balance=1.0, decision="Choose between two candidate patches")
def _():
    L = defaultdict(list)
    for z in small_fixes(): L[(len(z[3]) > len(z[2])) - (len(z[3]) < len(z[2]))].append(z)
    n = min(len(L[1]), len(L[-1]))
    for z in L[0] + sorted(L[1], key=lambda z: h("wv", z[0]["sha"]))[:n] + sorted(L[-1], key=lambda z: h("wv", z[0]["sha"]))[:n]:
        x, p, old, new = z; l = rng("ab", x["sha"]).choice("AB"); a, b = (new, old) if l == "A" else (old, new)
        yield Cand(x["repo"] + ":" + x["sha"], "Project: %s\nFile: %s\n\nVERSION A\n%s\n\nVERSION B\n%s" % (pname(x["repo"]), p, a, b), l, None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, message=subject(x["subject"])), x["repo"] + "@" + x["sha"], day(x))
@family("real_bug_still_in_code", "code-review", "noul", "later_record", "verify", "Is the repair that the note describes already in this code?", {"yes": "Yes: the code shown is the repaired version.", "no": "No: the code shown still has the problem."},
        "Code exactly as the project published it, either before or after the commit that carries the note. The versions with the problem are bugs that stood in the published code. The bug was found by the project, not by us.", DIFF, balance=1.0, real=True, cap=4000, decision="Tell whether a fix is in the version a customer runs")
def _():
    for x, p, old, new in small_fixes(4):
        b = body(x, 500); y = rng("rb", x["sha"]).random() < .5
        if len(subject(x["subject"]).split()) < 5: continue
        yield Cand(x["repo"] + ":" + x["sha"], "NOTE\n%s%s\n\nCODE\nProject: %s\nFile: %s\n%s" % (subject(x["subject"]), "\n" + b if b else "", pname(x["repo"]), p, new if y else old), "yes" if y else "no", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, shown="after" if y else "before"), x["repo"] + "@" + x["sha"], day(x))

@family("pull_request_merged", "code-review", "noul", "later_record", "forecast", "Was this pull request merged in the end?", {"yes": "Yes: it was merged.", "no": "No: it was closed without being merged."},
        "The merge mark that GitHub set on the pull request later. As many merged as other requests are taken from each project and month; in the projects themselves most are merged. Drafts, requests written by bots, reverts, copies to release branches and requests marked as not for merging are left out. Labels, names and links are withheld.", ["github-pull-requests"], balance=1.0, cap=16000, natural={"yes": .862, "no": .138}, decision="Decide which pull requests to review first")
def _():
    by = defaultdict(lambda: ([], [])); X = list(rows("select * from {github-pull-requests}")); form = Counter((x["repo"], l.strip()) for x in X for l in set((x["body"] or "").split("\n")) if len(l.strip()) > 5)          # lines that stand in many requests of a project come from its form
    for x in X:
        if REVERT.search(x["title"]) or re.search(r"(?i)\b(?:do not (?:merge|review)|don't merge|dnm|wip|rollup|cherry.?pick|backport|automated|roll(?:s|ed)? [\w./ -]{2,40} (?:from|to))\b|\[(?:beta|stable|release[^\]]*)\]|^test(?:ing)?$", x["title"] + " " + (x["body"] or "")[:200]) or len(x["title"]) < 12: continue
        by[x["repo"], utc(x["created"])[:7]][x["merged"]].append(x)
    for c, (a, b) in sorted(by.items()):
        n = min(len(a), len(b))
        for x in sorted(a, key=lambda x: h("pr", x["number"]))[:n] + sorted(b, key=lambda x: h("pr", x["number"]))[:n]:
            b_ = re.sub(r"(?im)^\s*(?:r\?|try-job|/\w[\w-]*|cc|fix(?:es|ed)?|close[sd]?|resolve[sd]?|part of|related to)\b.*$", "", nolinks("\n".join(l for l in (x["body"] or "").split("\n") if form[x["repo"], l.strip()] < 15)))
            yield Cand("%s#%s" % (x["repo"], x["number"]), "Project: %s\nTitle: %s\n%s" % (pname(x["repo"]), nameless(re.sub(r"\s*\(?#\d+\)?", "", x["title"]), False), re.sub(r"#\d+", "#[number]", clean(nameless(private_report(b_), False), 1100))), "yes" if x["merged"] else "no", None, "%s#%s" % (x["repo"], x["number"]), x["url"], {"project": x["repo"], "licence": x["licence"], "pull_request": x["number"], "merged": x["merged"], "closed": utc(x["closed"])}, "%s#%s" % (x["repo"], x["number"]), x["closed"])

# ------------------------------------------------------------------ bugs and issues
@functools.lru_cache(400000)
def words(s): return frozenset(re.findall(r"[a-z]{3,}", re.sub(r"([a-z])([A-Z])", r"\1 \2", s).lower()))
def alike(a, b): a, b = words(a), words(b); return len(a & b) / (len(a | b) or 1)
@family("commit_that_caused_bug", "bug-triage", "choice", "publisher_field", "match", "Which earlier change introduced the bug that this fix repairs?", {},
        "The commit that the fix names in its `Fixes:` trailer, which is removed from the text shown. All options are earlier commits that touched the same files.", HIST, cap=16000, decision="Find the change that broke something")
def _():
    for x in many(HIST, "near is not null"):
        (sha, right), *w = json.loads(x["near"]); right = subject(right); b = x["body"] or ""
        if right.lower() in (x["subject"] + b).lower() or right.lower() in (subject(x["subject"]) + nameless(b)).lower() or len(x["subject"]) < 15: continue
        r = rng("cb", x["sha"]); w = [subject(s) for _, s in w if not REVERT.search(s)]; t = x["subject"] + " " + b; w = sorted(dict.fromkeys(w), key=lambda s: (-alike(s, t), s)); w = [s for s in w if s.lower() != right.lower()]; w = w[:3] + r.sample(w[3:], min(2, len(w[3:])))
        if len(w) < 4: continue
        o, l = lettered(r, right, w); x = {**x, "body": re.sub(r"\b[0-9a-f]{8,40}\b", "[commit]", b)}
        yield Cand("%s:%s" % (x["repo"], x["subject"].lower()), message(x), l, o, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, introduced_by=sha, introduced_subject=right), x["repo"] + "@" + x["sha"], day(x))

FORM = re.compile(r"(?im)^\s*(?:#+ .*|type: <b>.*|\*\*(?:describe|to reproduce|expected|screenshots?|additional|version|is your feature|describe the).*|-? ?\[[ x]\].*|vs ?code version.*|os version.*|version:.*|commit:.*|date:.*|electron.*|chromium:.*|node\.?js:.*|v8:.*|modes:.*|remote os.*|cc:? .*|<\w+.*|</\w+.*|\|.*\|.*|```\w*|_no response_|\[(?:paste|upload|insert|attach)[^\]\n]*\])\s*$")
TAGTITLE = re.compile(r"(?i)^\s*(?:\[[^\]]{1,40}\]\s*|(?:bug|feature request|feature|proposal|question|docs?|tracking issue(?: for)?|flak(?:e|y|ing)(?: test)?|failing test|regression|ice|rfc|disabled|umbrella)\s*:\s*)+")
def nolinks(b): return re.sub(r"(?:\[link\]\)?[ \t]*\n\s*){2,}", "[links]\n", re.sub(r"\[([^\]\n]{1,200})\]\(\[link\]\)?|!\[[^\]\n]*\]\(?\[link\]\)?", lambda m: m.group(1) or "[picture]", FORM.sub("", re.sub(r"\x1b?\[(?:\d{1,3}(?:;\d{1,3})*)?m", "", b or ""))))     # links written in Markdown lost their closing bracket together with the address
COMMAND = re.compile(r"(?im)^[ \t>*`-]*/(?:kind|sig|wg|committee|area|priority|triage|milestone|label|assign|unassign|cc|uncc|lifecycle|help|good-first-issue|reopen|close|retest|test|cherry-?pick|hold|lgtm|approve|transfer(?:-issue)?|retitle|remove-[\w-]+)(?=[ \t:`]|$).*$|^[ \t>*`-]*@(?:user|rustbot|triagebot|pytorchbot|pytorchmergebot) (?:label|labels|claim|modify|ping|prioritize|assign)\b.*$")
def report(x, n=1100):
    """The title and the text of an issue without the commands to the project's bots, because these name the labels."""
    b = clean(nameless(private_report(nolinks(COMMAND.sub("", x["body"] or ""))), False), n); return "Project: %s\nTitle: %s\n%s" % (pname(x["repo"]), nameless(private_report(TAGTITLE.sub("", x["title"]).strip(" :-\t")), False), b)
def issue_rows(keys=None):
    for x in many(keys or ISS):
        if len(TAGTITLE.sub("", x["title"]).strip()) >= 12 and "#!watchflakes" not in (x["body"] or "")[:80] and not re.search(r"(?i)package removal request|^DISABLED |% flaky$| flaked \d+ times|\bbackport\]|^tracking issue for release notes", x["title"]) and "infra: auto flake bot" not in x["labels"]: yield x          # without tickets that a program opened
def tracker(x, **kw): return {"project": x["repo"], "licence": x["licence"], "issue": x["number"], "labels": x["labels"][:12], **kw}
def icand(x, state, label, opts=None, date=None, **kw): return Cand("%s#%s" % (x["repo"], x["number"]), state, label, opts, "%s#%s" % (x["repo"], x["number"]), x["url"], tracker(x, **kw), "%s#%s" % (x["repo"], x["number"]), date or x["created"])
TYPE = {"bug": "Bug: something does not work as it should", "feature": "Feature request or enhancement", "docs": "Documentation problem", "test": "Failing or flaky test in the project's own test runs", "question": "Question or request for help, not a defect"}
TYPES = {"bug": "bug", "kind/bug": "bug", "C-bug": "bug", "c: regression": "bug", "c: crash": "bug", "crash": "bug", "miscompilation": "bug", "feature-request": "feature", "kind/feature": "feature", "C-feature-request": "feature", "C-enhancement": "feature", "c: new feature": "feature", "c: proposal": "feature", "enhancement": "feature", "feature": "feature", "FeatureRequest": "feature", "Proposal": "feature", "kind/documentation": "docs", "A-docs": "docs", "d: api docs": "docs", "documentation": "docs", "Documentation": "docs", "module: docs": "docs", "kind/flake": "test", "kind/failing-test": "test", "module: flaky-tests": "test", "c: flake": "test", "*question": "question", "question": "question", "C-discussion": "question", "triage/support": "question", "r: invalid": None, "invalid": None, "spam": None}
@family("issue_type", "bug-triage", "choice", "publisher_field", "classify", "What kind of issue is this?", TYPE, "The label that the project's maintainers gave the issue. Issues with labels of two kinds are left out, and so are the headings of the project's issue form.", ISS, decision="Sort new issues")
def _():
    for x in issue_rows():
        k = {TYPES[l] for l in x["labels"] if l in TYPES}
        if len(k) == 1 and None not in k: yield icand(x, report(x), k.pop())

SIGS = {"api-machinery": "API Machinery: the API server, custom resources, admission, garbage collection, client libraries", "apps": "Apps: deployments, jobs, stateful and daemon sets, how applications are run", "architecture": "Architecture: design principles, conformance, code organisation, dependencies", "auth": "Auth: authentication, authorization, secrets, service accounts, policy", "autoscaling": "Autoscaling: scaling of workloads and of nodes",
        "cli": "CLI: kubectl and related tools", "cloud-provider": "Cloud Provider: the interface to the clouds, load balancers and nodes of a provider", "cluster-lifecycle": "Cluster Lifecycle: deploying and upgrading clusters, kubeadm", "contributor-experience": "Contributor Experience: the project's own process for contributors", "docs": "Docs: documentation", "etcd": "etcd: the store behind the API server",
        "instrumentation": "Instrumentation: metrics, logs, events and traces", "k8s-infra": "K8s Infra: the project's own cloud accounts, registries and build clusters", "network": "Network: services, proxy, DNS, network policy", "node": "Node: the kubelet, pods on a host, container runtime, resources", "release": "Release: building and publishing releases", "scalability": "Scalability: goals and tests for very large clusters",
        "scheduling": "Scheduling: where pods are placed", "security": "Security: security of the project as a whole", "storage": "Storage: volumes, attaching, mounting, storage drivers", "testing": "Testing: the test framework and test infrastructure", "windows": "Windows: Windows nodes and containers"}
@family("issue_team", "bug-triage", "choice", "publisher_field", "classify", "Which special interest group (SIG) of the Kubernetes project should take this issue?", SIGS,
        "The one `sig/` label on the closed issue in Kubernetes' tracker, set by the reporter, by a maintainer or on their command. Issues with two groups are left out. Commands and mentions that name a group are removed from the text. The wording of the options is ours, after the project's own list of groups.", ["github-issues-apache"], balance=4.0, decision="Route an issue to the team that owns it")
def _():
    for x in issue_rows(["github-issues-apache"]):
        k = [l[4:] for l in x["labels"] if l.startswith("sig/")]
        if x["repo"] != "kubernetes/kubernetes" or len(k) != 1 or k[0] not in SIGS: continue
        yield icand(x, re.sub(r"(?i)(?:@?[\w-]*/)?\b(?:k8s-)?sigs?[/ _-]+[a-z][\w-]*(?: (?:machinery|lifecycle|provider|experience|infra))?", "[group]", report(x)), k[0])

AREA = {"flutter/flutter": r"^(?:f|a|d|e|p|platform|engine|t|package|framework)(?:: |-)|^(?:tool|engine|framework|web|browser: .*)$", "microsoft/vscode": r"^(?:terminal[\w-]*|debug[\w-]*|editor-[\w-]+|git|scm|search|notebook[\w-]*|extensions?|extension-[\w-]+|tasks?|testing|settings[\w-]*|keybindings[\w-]*|themes?|workbench-[\w-]+|file-[\w-]+|explorer[\w-]*|markdown|typescript|javascript|html|css-less-scss|emmet|languages-[\w-]+|snippets|remote[\w-]*|chat[\w-]*|inline-[\w-]+|comments|timeline|webview[\w-]*|accessibility|l10n[\w-]*|install-update|proxy|telemetry|intellisense[\w-]*|json|php|outline|simple-browser|merge-editor|diff-editor|authentication|github|output|perf[\w-]*|window-[\w-]+|zoom|titlebar|menus|suggest|unicode[\w-]*|font-rendering|gpu|sandbox|wsl)$", "rust-lang/rust": r"^A-", "pytorch/pytorch": r"^(?:module: |oncall: )", "llvm/llvm-project": r"^(?:clang(?::[\w+-]+)?|clang-tidy|clang-format|clangd|clang-tools-extra|backend:[\w -]+|llvm:[\w-]+|mlir(?::[\w-]+)?|flang(?::[\w-]+)?|lldb|lld(?::[\w-]+)?|libc\+\+|libc|compiler-rt[\w:-]*|polly|openmp[\w:-]*|bolt|clangir|tools:[\w-]+|vectorizers|loopoptim|debuginfo|c\+\+(?:\d\d)?|coroutines|tablegen)$"}
VAGUE = {"module: flaky-tests", "module: tests", "module: regression", "module: docs", "A-docs", "a: quality", "module: error checking", "module: correctness (silent)", "module: crash", "module: performance", "module: ci", "module: memory usage", "oncall: pt2", "a: tests", "module: internals", "t: flutter driver", "p: first party", "p: third party", "package", "a: debugging", "a: production", "module: assert failure", "module: rocm", "module: windows", "module: macos", "a: annoyance", "module: ux", "module: reproducibility", "A-diagnostics", "platform-host-arm", "a: error message", "e: OS-version specific", "e: device-specific", "clang", "module: edge cases", "module: half", "triage", "flang", "mlir", "llvm", "lldb"}
@family("issue_component", "bug-triage", "choice", "publisher_field", "match", "Which area label did the project's maintainers give this issue?", {}, "The area label on the issue. An option is left out if the issue also carries it, and so are labels that are not about a part of the product. Wrong options are other area labels of the same project.", ISS, decision="File an issue under the right part of the product")
def _():
    X = defaultdict(list)
    for x in issue_rows(): X[x["repo"]].append(x)
    for repo, xs in sorted(X.items()):
        if repo not in AREA: continue
        a = re.compile(AREA[repo]); has = lambda x: [l for l in x["labels"] if a.search(l) and l not in VAGUE]; n = Counter(l for x in xs for l in has(x)); top = sorted(l for l, c in n.items() if c >= 12); used = Counter()
        for x in sorted(xs, key=lambda x: h("ic", x["number"])):
            mine = [l for l in has(x) if l in top]
            if not mine or len(mine) > 3: continue
            r = rng("ic2", repo, x["number"]); right = min(mine, key=lambda l: (n[l], l)); used[right] += 1
            if used[right] > 420: continue
            pre = re.split(r"[:/-]", right)[0]; pool = [l for l in top if l not in has(x)]; near = [l for l in pool if re.split(r"[:/-]", l)[0] == pre]
            if len(pool) < 5: continue
            w = r.sample(near, min(3, len(near))); w += r.sample([l for l in pool if l not in w], 5 - len(w)); o, l = lettered(r, right, w); yield icand(x, report(x), l, o, area=right)

@family("issue_priority", "bug-triage", "score", "publisher_field", "classify", "Which priority did the Flutter team give this issue?", {"0": "P3: currently less important to the project", "1": "P2: important to work on, but not at the top of the work list", "2": "P1: high priority, at the top of the work list, to be fixed in months", "3": "P0: it stops the release, holds up the whole team or blocks a top customer, to be fixed in weeks"},
        "The priority label that the Flutter team's triage gave the issue. The meaning of the levels follows the team's published issue guide.", ["github-issues-bsd"], decision="Decide what to work on first")
def _():
    for x in issue_rows(["github-issues-bsd"]):
        if x["repo"] != "flutter/flutter": continue
        k = [l for l in x["labels"] if l in ("P0", "P1", "P2", "P3")]
        if len(k) == 1: yield icand(x, report(x), str(3 - int(k[0][1])))

ENDS = {"fixed": "Completed: the project fixed it or built it", "duplicate": "Duplicate of an issue that was already known", "rejected": "Closed without a change: works as designed, out of scope or will not be done", "no_repro": "Closed because nobody could reproduce it or the reporter gave too little information"}
ENDL = {"*duplicate": "duplicate", "r: duplicate": "duplicate", "duplicate": "duplicate", "*as-designed": "rejected", "*out-of-scope": "rejected", "wontfix": "rejected", "r: wontfix": "rejected", "r: working as intended": "rejected", "r: invalid": "rejected", "*caused-by-extension": "rejected", "WorkingAsIntended": "rejected", "invalid": "rejected", "*not-reproducible": "no_repro", "r: cannot reproduce": "no_repro", "worksforme": "no_repro", "r: timeout": "no_repro", "*unable-to-reproduce": "no_repro", "S-needs-repro": "no_repro", "triage/not-reproducible": "no_repro"}
@family("issue_outcome", "bug-triage", "choice", "later_record", "forecast", "How was this issue closed in the end?", ENDS, "The closing reason and closing label on the tracker, set after the report was written. Issues whose reason and label disagree are left out.", ISS, cap=16000, balance=2.0, decision="Decide which reports to look into first")
def _():
    for x in issue_rows():
        k = {ENDL[l] for l in x["labels"] if l in ENDL}
        if x["reason"] == "duplicate": k.add("duplicate")
        if x["reason"] == "completed" and not k: k.add("fixed")
        if len(k) != 1 or "spam" in x["labels"] or (k == {"fixed"} and (x["comments"] < 1 or set(x["labels"]) & {"info-needed", "*question", "triage/support", "lifecycle/rotten", "invalid", "r: solved", "waiting for response", "waiting for customer response", "in triage"})): continue
        yield icand(x, report(x), k.pop(), date=x["closed"], reason=x["reason"])

@family("faulty_file", "bug-triage", "choice", "later_record", "match", "Which file did the project change to fix this issue?", {}, "The commit that closes the issue, as its message says, and that changes one source file besides tests. Wrong options are files of the same project that lie nearest and that no commit changed for this issue.", ISS + HIST, decision="Find where a reported bug sits")
def _():
    I = {(x["repo"], x["number"]): x for x in issue_rows()}; F = defaultdict(set); X = []
    for x in many(HIST):
        for f in x["files"]:
            if CODE.search(f) and not TESTP.search(f): F[x["repo"]].add(f)
        if x["closes"] and not x["is_revert"]: X.append(x)
    U = defaultdict(set)          # the files under every folder
    for repo in {x["repo"] for x in X}:
        for f in F[repo]:
            for i in range(f.count("/") + 1): U[repo, "/".join(f.split("/")[:i])].add(f)
    also, done = defaultdict(set), set()          # every file that some commit changed for the same issue: none of them may stand as a wrong option
    for x in X:
        for n in x["closes"]: also[x["repo"], int(n)].update(x["files"])
    for x in sorted(X, key=lambda x: (x["ts"], x["sha"])):
        src = [f for f in x["files"] if CODE.search(f) and not TESTP.search(f)]; hit = [I[x["repo"], int(n)] for n in x["closes"] if (x["repo"], int(n)) in I]
        if len(src) != 1 or len(hit) != 1 or x["n_files"] > 8 or utc(hit[0]["created"]) > datetime.datetime.fromtimestamp(x["ts"], datetime.timezone.utc).date().isoformat(): continue
        right, i = src[0], hit[0]; r = rng("ff", x["sha"]); s = report(i, 1300)
        me = (x["repo"], i["number"])
        if os.path.basename(right) in s or len(s) < 150 or me in done: continue
        done.add(me); d = right.split("/"); pool = next((p for i in range(len(d) - 1, -1, -1) if len(p := U[x["repo"], "/".join(d[:i])] - also[me]) >= 5), F[x["repo"]] - also[me])          # the closest folder with enough files
        near = sorted(pool, key=lambda f: (-len(os.path.commonprefix([d, f.split("/")])), -alike(os.path.basename(f), os.path.basename(right) + " " + i["title"]), h(f, x["sha"])))[:5]
        if len(near) < 4: continue
        o, l = lettered(r, right, near); yield icand(i, s, l, o, date=day(x), fixed_by=x["sha"], file=right)

# ------------------------------------------------------------------ what code does
def fn_rows(where="true"): return many(PYF, where)
def fn_url(x): return "https://github.com/%s/blob/HEAD/%s#L%d" % (x["repo"], x["path"], x["line"])
def fproof(x, **kw): return {"project": x["repo"], "licence": x["licence"], "file": x["path"], "line": x["line"], "function": x["name"], **kw}
def anonymous(x): return re.sub(r"\b%s\b" % re.escape(x["name"]), "f", x["code"])
@family("function_description", "code-behaviour", "choice", "publisher_field", "match", "Which description did the authors write for this function?", {}, "The first paragraph of the function's own docstring, which is cut out. The function's name is replaced by f. Wrong options are docstrings from the same file or folder.", PYF, cap=16000, decision="Find the function that does what is needed")
def _():
    by = defaultdict(list); X = [x for x in fn_rows("doc is not null and length(doc)>=25") if not re.match(r"(?i)(?:see |todo|deprecated|return self|:param|args:|parameters|(?:original )?authors?\b|@|\.\.)", x["doc"])]; one = lambda x: clean(re.split(r"(?<=[a-z)`])\.\s|\n(?=:|\w+:|-|\*)", x["doc"])[0], 220).rstrip(".")
    for x in X:
        x["d"] = one(x)
        for k in (x["path"], os.path.dirname(x["path"]), x["path"].split("/")[0]): by[x["repo"], k].append(x["d"])
    for x in X:
        if len(x["d"]) < 20 or len(x["code"].split("\n")) < 4: continue
        r = rng("fd", x["repo"], x["path"], x["line"]); w = []
        for k in (x["path"], os.path.dirname(x["path"]), x["path"].split("/")[0]):
            p = sorted({d for d in (by[x["repo"], k] if len(by[x["repo"], k]) <= 60 else r.sample(by[x["repo"], k], 60)) if len(d) >= 20 and d.lower() != x["d"].lower() and alike(d, x["d"]) < .8} - set(w)); p.sort(key=lambda d: (-alike(d, x["d"]), d)); w += p[:2] + r.sample(p[2:], min(3, len(p[2:]))); w = w[:5]
            if len(w) == 5: break
        if len(w) < 5: continue
        c = anonymous(x); o, l = lettered(r, x["d"], w)
        if x["d"].lower() in c.lower(): continue
        yield Cand("%s/%s" % (x["repo"], x["path"]), "Project: %s\n\n%s" % (pname(x["repo"]), c), l, o, "%s/%s:%d" % (x["repo"], x["path"], x["line"]), fn_url(x), fproof(x))

FLIP = {ast.Lt: "<=", ast.LtE: "<", ast.Gt: ">=", ast.GtE: ">", ast.Eq: "!=", ast.NotEq: "==", ast.Is: "is not", ast.IsNot: "is", ast.In: "not in", ast.NotIn: "in"}; SIGN = {ast.Lt: "<", ast.LtE: "<=", ast.Gt: ">", ast.GtE: ">=", ast.Eq: "==", ast.NotEq: "!=", ast.Is: "is", ast.IsNot: "is not", ast.In: "in", ast.NotIn: "not in"}
def edits(code):
    """Every single change that keeps the program valid and alters what it does: (start, end, new text, kind)."""
    t = ast.parse(code); L = code.split("\n"); at = [0]; out = []
    for l in L: at.append(at[-1] + len(l.encode()) + 1)
    B = code.encode(); pos = lambda ln, col: at[ln - 1] + col; seg = lambda n: (pos(n.lineno, n.col_offset), pos(n.end_lineno, n.end_col_offset))
    for n in ast.walk(t):
        if isinstance(n, ast.Compare) and len(n.ops) == 1 and type(n.ops[0]) in FLIP:
            a, z = seg(n.left)[1], seg(n.comparators[0])[0]; mid = B[a:z].decode(); s = SIGN[type(n.ops[0])]
            if mid.count(s) == 1: out.append((a, z, mid.replace(s, FLIP[type(n.ops[0])]), "comparison"))
        elif isinstance(n, ast.BoolOp):
            a, z = seg(n.values[0])[1], seg(n.values[1])[0]; mid = B[a:z].decode(); s = "and" if isinstance(n.op, ast.And) else "or"
            if len(n.values) == 2 and re.fullmatch(r"\)*\s+%s\s+\(*" % s, mid): out.append((a, z, mid.replace(s, "or" if s == "and" else "and"), "logic"))
        elif isinstance(n, ast.BinOp) and isinstance(n.op, (ast.Add, ast.Sub)) and not (isinstance(n.left, ast.Constant) and isinstance(n.left.value, str)) and not isinstance(n.right, (ast.JoinedStr, ast.List)) and not (isinstance(n.right, ast.Constant) and isinstance(n.right.value, str)):
            a, z = seg(n.left)[1], seg(n.right)[0]; mid = B[a:z].decode(); s = "+" if isinstance(n.op, ast.Add) else "-"
            if mid.count(s) == 1: out.append((a, z, mid.replace(s, "-" if s == "+" else "+"), "arithmetic"))
        elif isinstance(n, ast.Constant) and n.value is True or isinstance(n, ast.Constant) and n.value is False: out.append((*seg(n), str(not n.value), "constant"))
        elif isinstance(n, ast.Constant) and type(n.value) is int and n.value in (0, 1, 2): out.append((*seg(n), str({0: 1, 1: 0, 2: 1}[n.value]), "number"))
        elif isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not): out.append((seg(n)[0], seg(n.operand)[0], "", "negation"))
        elif isinstance(n, (ast.If, ast.While)) and not isinstance(n.test, (ast.Compare, ast.BoolOp, ast.UnaryOp, ast.NamedExpr)): out.append((seg(n.test)[0], seg(n.test)[0], "not ", "negation"))
        elif isinstance(n, ast.Call) and len(n.args) == 2 and not n.keywords and not any(isinstance(a, ast.Starred) for a in n.args) and ast.dump(n.args[0]) != ast.dump(n.args[1]) and isinstance(n.func, ast.Name) and n.func.id in ("isinstance", "getattr", "divmod", "pow", "range", "zip", "issubclass", "setattr") and n.func.id in ("range",):
            (a, b), (c, d) = seg(n.args[0]), seg(n.args[1]); out.append((a, d, (B[c:d] + B[b:c] + B[a:b]).decode(), "argument order"))
        elif isinstance(n, ast.Name) and n.id in ("min", "max", "any", "all") and isinstance(n.ctx, ast.Load): out.append((*seg(n), {"min": "max", "max": "min", "any": "all", "all": "any"}[n.id], "function"))
        elif isinstance(n, (ast.Continue, ast.Break)): out.append((*seg(n), "break" if isinstance(n, ast.Continue) else "continue", "loop control"))
    return sorted(set(out))
def edit(code, e): B = code.encode(); return (B[:e[0]] + e[2].encode() + B[e[1]:]).decode()
@family("function_was_altered", "code-behaviour", "noul", "injected_error", "verify", "Does this function do what its description says, or was its logic changed in one place?", {"yes": "It does what the description says.", "no": "One operator, constant or condition was changed, so it does something else."},
        "Functions as published, with their own docstring. In half of the items code changes one operator, constant, condition or loop statement to its opposite. The unchanged ones were not tested for bugs of their own.", PYF, balance=1.0, cap=16000, decision="Review a generated or edited function")
def _():
    for x in fn_rows("doc is not null and length(doc)>=30"):
        r = rng("fa", x["repo"], x["path"], x["line"]); c = x["code"]
        try: E = edits(c)
        except (SyntaxError, ValueError): continue
        if len(E) < 2: continue
        ks = sorted({e[3] for e in E}); k = r.choice(ks); e = r.choice([z for z in E if z[3] == k]); ev = {}
        if r.random() < .5:
            new = edit(c, e)
            try: ast.parse(new)
            except SyntaxError: continue
            i = c.encode()[:e[0]].decode().count("\n"); ev = {"error": k, "true_line": c.split("\n")[i].strip()[:200], "changed_line": new.split("\n")[i].strip()[:200]}; c = new
        yield Cand("%s/%s" % (x["repo"], x["path"]), "Project: %s\nDescription: %s\n\n%s" % (pname(x["repo"]), x["doc"], c), "no" if ev else "yes", None, "%s/%s:%d" % (x["repo"], x["path"], x["line"]), fn_url(x), fproof(x, **ev))

EXC = {"ValueError": "ValueError: the argument has the right type but an unacceptable value", "TypeError": "TypeError: the argument or operation has the wrong type", "RuntimeError": "RuntimeError: a failure or wrong state that fits no other class", "NotImplementedError": "NotImplementedError: this case or method is not supported yet", "AttributeError": "AttributeError: an object has no such attribute"}
@family("exception_to_raise", "code-behaviour", "choice", "publisher_field", "classify", "Which exception does the project raise at the marked place?", EXC, "The exception class in the published code. It is cut out at the marked place, and code that raises or names the same class elsewhere in the text shown is left out.", PYF, decision="Choose the error a caller can handle")
def _():
    for x in fn_rows("code like '%raise %Error(%'"):
        ms = list(re.finditer(r"\braise (%s)\(" % "|".join(EXC), x["code"]))
        if not ms: continue
        r = rng("ex", x["repo"], x["path"], x["line"]); m = r.choice(ms); c = x["code"]; k = m.group(1)
        if len(re.findall(r"\b%s\b" % k, c)) != 1 or k in (x["doc"] or ""): continue
        yield Cand("%s/%s" % (x["repo"], x["path"]), "Project: %s\n\n%s" % (pname(x["repo"]), c[:m.start()] + "raise <WHICH EXCEPTION?>(" + c[m.end():]), k, None, "%s/%s:%d" % (x["repo"], x["path"], x["line"]), fn_url(x), fproof(x, exception=k))

@family("log_level", "code-behaviour", "score", "publisher_field", "classify", "At which level does the project write this log message?", {"0": "Debug or trace: detail for developers only", "1": "Info: normal events an operator may want to see", "2": "Warn: something unexpected, but the work goes on", "3": "Error: an operation failed"},
        "The method that the published code calls (trace, debug, info, warn or error). It is cut out at the marked place. Code before the call is shown.", ["java-log-statements"], cap=16000, decision="Choose what wakes somebody up")
def _():
    for x in rows("select * from {java-log-statements}"):
        k = {"trace": "0", "debug": "0", "info": "1", "warn": "2", "error": "3"}[x["level"]]; c, n = re.subn(r"\b(LOG|LOGGER|log|logger)\.%s\((?=[^;]*;?\s*$)" % x["level"], r"\1.<WHICH LEVEL?>(", x["context"])
        L = x["context"].split("\n"); i = max((j for j, l in enumerate(L) if x["call"][:60] and x["call"][:60] in l), default=None)
        if i is None: continue
        a = re.sub(r"\b(LOG|LOGGER|log|logger)\.%s\(" % x["level"], r"\1.<WHICH LEVEL?>(", "\n".join(L[i:])); b = "\n".join(l for l in L[:i] if not re.search(r"\b(?:LOG|LOGGER|log|logger)\.(?:is|trace|debug|info|warn|error)", l))
        if "<WHICH LEVEL?>" not in a or re.search(r"\.(?:is)?%s(?:Enabled)?\b" % x["level"], a + b, re.I): continue
        yield Cand("%s/%s" % (x["repo"], x["path"]), "Project: %s\nFile: %s\n\n%s\n%s" % (pname(x["repo"]), os.path.basename(x["path"]), b, a), k, None, "%s/%s:%d" % (x["repo"], x["path"], x["line"]), "https://github.com/%s/blob/HEAD/%s#L%d" % (x["repo"], x["path"], x["line"]), {"project": x["repo"], "licence": "Apache-2.0", "file": x["path"], "line": x["line"], "level": x["level"]})
@family("log_line_source", "config-operations", "choice", "publisher_field", "match", "Which class writes this log message?", {}, "The class whose published source holds the log call. Placeholders for values are shown as <value>. Wrong options are classes of the same project that also write log messages, nearest folder first.", ["java-log-statements"], cap=16000, decision="Find the component behind a line in the log")
def _():
    X = list(rows("select * from {java-log-statements}")); by = defaultdict(set); name = lambda p: os.path.basename(p)[:-5]
    for x in X: by[x["repo"]].add(x["path"])
    seen = Counter((x["repo"], x["message"]) for x in X)
    for x in X:
        m = re.sub(r"\{\}|%[-\d.]*[sdxfn]", "<value>", x["message"]).replace("\\n", " ").strip()
        if len(m) < 25 or seen[x["repo"], x["message"]] > 1 or name(x["path"]).lower() in m.lower().replace(" ", ""): continue
        d = x["path"].split("/"); r = rng("ls", x["repo"], x["path"], x["line"]); near = sorted(by[x["repo"]] - {x["path"]}, key=lambda p: (-len(os.path.commonprefix([d, p.split("/")])), h(p, x["line"])))[:14]; w = sorted({name(p) for p in near} - {name(x["path"])}); w = r.sample(w, min(5, len(w)))
        if len(w) < 5: continue
        o, l = lettered(r, name(x["path"]), w); yield Cand("%s/%s" % (x["repo"], x["path"]), "Product: Apache %s\nLevel: %s\nMessage: %s" % (pname(x["repo"]), x["level"].upper(), m), l, o, "%s/%s:%d" % (x["repo"], x["path"], x["line"]), "https://github.com/%s/blob/HEAD/%s#L%d" % (x["repo"], x["path"], x["line"]), {"project": x["repo"], "licence": "Apache-2.0", "file": x["path"], "line": x["line"]})

# ------------------------------------------------------------------ tests and continuous integration
ISTEST = re.compile(r"(?:^|/)tests?\.py$|(?:^|/)test_[^/]*$|(?:_test|\.test|\.spec|_spec|_unittest|Test|Tests|TestCase|Spec|IT)\.[a-z]+$")     # a file with tests, not a helper in a test folder
@family("test_file_for_change", "tests-ci", "choice", "publisher_field", "match", "Which test file did the author change together with this source file?", {}, "The commit itself: it changes exactly one source file and one test file. The test file is left out of the text shown. Wrong options are test files of the same project with the most similar paths.", HIST + DIFF, decision="Pick the tests to run or extend for a change")
def _():
    T = defaultdict(set); X = {}
    for x in itertools.chain(many(HIST, "is_revert is null"), many(DIFF)):
        f = x["files"] if not isinstance(x["files"], str) else [p for p, _, _ in json.loads(x["files"])]; t = [p for p in f if TESTP.search(p) and CODE.search(p)]; T[x["repo"]].update(p for p in t if ISTEST.search(p))
        if len(f) == 2 and len(t) == 1 and ISTEST.search(t[0]) and (x["repo"], x["sha"]) not in X: X[x["repo"], x["sha"]] = (x, t[0], [p for p in f if p != t[0]][0])
    stem = lambda p: re.sub(r"(?i)^test_|(?:_test|\.test|\.spec|tests?|testcase|spec)$", "", os.path.basename(p).rsplit(".", 1)[0]).lower().replace("_", ""); by = {k: defaultdict(list) for k in T}
    for repo, s in T.items():
        for p in sorted(s):
            for w in words(p): by[repo][w].append(p)
    for (repo, sha), (x, t, src) in X.items():
        if not CODE.search(src): continue
        r = rng("tf", sha); n = Counter()
        for w in sorted(words(src)): n.update(r.sample(by[repo][w], min(80, len(by[repo][w]))))
        w = sorted((p for p in n if p != t and (os.path.basename(p) != os.path.basename(t) or os.path.basename(t) in ("tests.py", "test.py"))), key=lambda p: (-n[p] / (len(words(p)) + 3), h(p, sha)))[:5]
        if len(w) < 5 or (stem(src) == stem(t) and r.random() < .6): continue          # most pairs share a name: a part of these is enough
        o, l = lettered(r, t, w); yield Cand("%s:%s" % (repo, src), "Project: %s\nSource file changed: %s\nCommit: %s" % (pname(repo), src, subject(x["subject"])), l, o, sha, commit_url(repo, sha), proof(x, test_file=t), repo + "@" + sha, day(x))

FLAKY = re.compile(r"(?i)\bflak(?:e|y|es|iness|ey|ing)\b|\bintermittent|\bunstable test|non.?determinis|\bracy\b")
@family("flaky_test_or_not", "tests-ci", "noul", "publisher_field", "classify", "Did the author change this test because it was flaky, that is, it passed and failed without any change to the code?", {"yes": "Yes: the test was flaky.", "no": "No: the test was changed for another reason."},
        "The author's commit message, which is withheld: it calls the test flaky, intermittent, unstable or racy, or it says that the test is fixed, corrected or updated without any such word. Only commits that touch nothing but tests are used.", DIFF + ["git-diffs-tests"], balance=1.0, decision="Tell a flaky test from a broken one")
def _():
    for x in many(DIFF + ["git-diffs-tests"]):
        f = [p for p, _, _ in json.loads(x["files"])]; t = x["subject"] + " " + (x["body"] or "")
        if not all(TESTP.search(p) for p in f) or not any(CODE.search(p) for p in f): continue
        y = bool(FLAKY.search(t))
        if not y and not re.search(r"(?i)\bfix|correct|repair|broken|fail|stabili", x["subject"]) or re.search(r"(?i)stabili|timeout|race|typo|sporadic|random", x["subject"]) and not y: continue
        if FLAKY.search(x["patch"]) or re.search(r"(?i)flak", x["patch"]): continue
        yield Cand(x["repo"] + ":" + x["sha"], "Project: %s\n\n%s" % (pname(x["repo"]), tidy(x["patch"])), "yes" if y else "no", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, message=subject(x["subject"])), x["repo"] + "@" + x["sha"], day(x))

def glob_re(p):
    """A GitHub Actions path or branch filter as a regular expression: * stops at a slash, ** does not."""
    out = ""; i = 0
    while i < len(p):
        if p[i:i + 3] == "**/": out += "(?:.*/)?"; i += 3
        elif p[i:i + 2] == "**": out += ".*"; i += 2
        elif p[i] == "*": out += "[^/]*"; i += 1
        elif p[i] == "?": out += "[^/]"; i += 1
        else: out += re.escape(p[i]); i += 1
    return re.compile(out + r"\Z")
def picks(filters, name):
    """The last pattern that matches decides; ! takes a name out again."""
    hit = False
    for f in filters:
        if glob_re(f.lstrip("!")).match(name): hit = not f.startswith("!")
    return hit
@family("workflow_starts", "tests-ci", "noul", "arithmetic", "compute", "Does this push start the workflow? The branch must match `branches`. With `paths`, at least one changed file must match; with `paths-ignore`, at least one changed file must not match. Patterns are read in order and the last one that matches a name decides; a pattern with ! takes the name out again. * does not cross a slash, ** does.",
        {"yes": "Yes: the workflow runs.", "no": "No: the workflow is skipped."}, "Computed by code from the filter and the file list shown, under the rule that GitHub documents for push filters. The file lists are those of real commits; the filters are written by code from folders of the same project.", HIST, balance=1.0, cap=8000, decision="Predict which checks a push will start")
def _():
    D = defaultdict(list); X = [x for x in many(HIST, "is_revert is null and n_files between 1 and 7") if h("ws", x["sha"]) % 9 == 0]
    for x in X: D[x["repo"]].append(x)
    for x in X:
        r = rng("ws2", x["sha"]); f = x["files"]; pool = [p for y in r.sample(D[x["repo"]], min(6, len(D[x["repo"]]))) for p in y["files"]] + f * 2
        def pat():
            p = r.choice(pool); d = p.split("/"); e = os.path.splitext(p)[1]; k = r.randrange(6)
            if k == 0 and e: return "**/*" + e if r.random() < .5 else "*" + e
            if k == 1 and len(d) > 1: return d[0] + "/*"
            if k == 2 and len(d) > 2: return "/".join(d[:2]) + "/**"
            if k == 3 and len(d) > 1 and e: return d[0] + "/**/*" + e
            if k == 4 and len(d) > 2: return "/".join(d[:-1]) + "/*"
            return d[0] + "/**" if len(d) > 1 else p
        key = r.choice(["paths", "paths", "paths-ignore"]); P = list(dict.fromkeys(pat() for _ in range(r.randint(2, 4))))
        if key == "paths" and r.random() < .55: P.append("!" + pat())
        P = [p for i, p in enumerate(P) if p.lstrip("!") not in [q.lstrip("!") for q in P[:i]]]; B = r.choice([["main"], ["main", "release/*"], ["main", "release/**"], ["**", "!docs/**"]]); b = r.choice(["main", "main", "main", "release/2.4", "release/2.4/hotfix", "docs/readme"]) if len(B) > 1 else r.choice(["main"] * 6 + ["develop"])
        ok = picks(B, b) and (any(picks(P, p) for p in f) if key == "paths" else any(not picks(P, p) for p in f))
        q = lambda s: "'%s'" % s if s[0] in "*!" else s
        yield Cand(x["repo"] + ":" + x["sha"], "WORKFLOW\non:\n  push:\n    branches:\n%s\n    %s:\n%s\n\nPUSH to branch %s, files changed:\n%s" % ("\n".join("      - " + q(p) for p in B), key, "\n".join("      - " + q(p) for p in P), b, "\n".join("  " + p for p in f)), "yes" if ok else "no", None, x["sha"], commit_url(x["repo"], x["sha"]), proof(x, branch_matches=picks(B, b), files_that_match=[p for p in f if picks(P, p)]), x["repo"] + "@" + x["sha"])

# ------------------------------------------------------------------ programs that this file writes and runs itself
class TooLong(Exception): pass
SAFE = {k: __builtins__[k] if isinstance(__builtins__, dict) else getattr(__builtins__, k) for k in "abs all any bool dict divmod enumerate filter float int isinstance len list map max min print range repr reversed round set sorted str sum tuple zip ValueError KeyError IndexError ZeroDivisionError TypeError Exception AssertionError StopIteration next iter type object property __build_class__".split()}
def run_own(code, limit=4000):
    """Runs a program written by the generators below, with a limit on the lines it may execute -> what it prints, or the name of the error."""
    import sys
    out, n = [], [0]
    def trace(f, e, a):
        n[0] += 1
        if n[0] > limit: raise TooLong()
        return trace
    g = {"__builtins__": {**SAFE, "print": lambda *a: out.append(" ".join(map(str, a)))}, "__name__": "program"}; old = sys.gettrace()
    try: c = compile(code, "<program>", "exec"); sys.settrace(trace); exec(c, g)
    except TooLong: return None
    except Exception as e: out.append(type(e).__name__)
    finally: sys.settrace(old)
    return "\n".join(out)
def program(r):
    """A short program of two to four parts, each with one of the traps that reviewers look for."""
    xs = [r.randint(-9, 20) for _ in range(r.randint(4, 6))]; a, b, c = r.randint(2, 4), r.randint(0, 2), r.randint(3, 9); ws = r.sample("red blue green amber teal gold pink grey".split(), r.randint(3, 5)); n = r.randint(3, 6)
    P = [lambda: "total = 0\nfor i, x in enumerate(xs):\n    if x %% %d == %d:\n        total += x * i\n    elif x > %d:\n        total -= i\nout.append(total)" % (a, b % a, c),
         lambda: "n, steps = %d, 0\nwhile n > %d:\n    n = n // %d + %d\n    steps += 1\nout.append((n, steps))" % (r.randint(30, 400), a + 2, a, b % 2),
         lambda: "out.append(xs[%d:%s:%s])" % (r.choice([0, 1, -3]), r.choice(["", "-1", "4"]), r.choice(["2", "", "1"])),
         lambda: "out.append(xs[::-1][%d:%d])" % (b, b + 2),
         lambda: "out.append(sorted(xs, key=lambda x: (x %% %d, -x))[:%d])" % (a, n - 1),
         lambda: "count = {}\nfor w in words:\n    count[len(w)] = count.get(len(w), 0) + 1\nout.append(sorted(count.items()))",
         lambda: "def add(x, seen=[]):\n    seen.append(x)\n    return len(seen)\nadd(%d)\nout.append(add(%d) + add(%d, []))" % (a, b, c),
         lambda: "ys = xs%s\nys.append(%d)\nout.append(len(xs) + sum(ys[-2:]))" % (r.choice(["", "[:]"]), c),
         lambda: "fs = [lambda%s: i * %d for i in range(%d)]\nout.append([f() for f in fs])" % (r.choice(["", " i=i"]), a, r.randint(2, 4)),
         lambda: "def step(k):\n    try:\n        return %d // k\n    except ZeroDivisionError:\n        return -1\n    finally:\n        out.append(k)\nout.append(step(%d) + step(0))" % (r.randint(10, 60), a),
         lambda: "g = (x for x in xs if x > %d)\nfirst = sum(g)\nout.append((first, len(list(g))))" % b,
         lambda: "out.append((%d // %d, %d %% %d, round(%s)))" % (-r.randint(5, 19), a, -r.randint(5, 19), a, r.choice(["0.5", "1.5", "2.5", "3.5"])),
         lambda: "def f(k):\n    return k if k < %d else f(k - 1) + f(k - %d)\nout.append(f(%d))" % (a, a, n + 2),
         lambda: "head, *rest = xs\nout.append(head - max(rest) if len(rest) > %d else min(rest))" % r.choice([2, 3, 4]),
         lambda: "class Box:\n    items = []\n    def __init__(self, x):\n        %s\np, q = Box(%d), Box(%d)\nout.append(len(p.items) + q.items[0])" % (r.choice(["self.items.append(x)", "self.items = [x]"]), a, c),
         lambda: "text = '%s'\nout.append('-'.join(w[%d:] for w in text.split(',') if len(w) > %d))" % (",".join(ws), b, r.choice([3, 4])),
         lambda: "best = None\nfor w in words:\n    if best is None or len(w) %s len(best):\n        best = w\nout.append(best)" % r.choice([">", ">=", "<", "<="]),
         lambda: "grid = [[0] * %d] * %d\ngrid[0][%d] = %d\nout.append(sum(map(sum, grid)))" % (a, n - 2 if n > 3 else 2, b % a, c),
         lambda: "for x in xs:\n    if x < %d:\n        continue\n    if x > %d:\n        break\n    out.append(x)\nelse:\n    out.append('end')" % (b, r.randint(8, 18)),
         lambda: "a, b = set(xs[:3]), set(xs[2:])\nout.append((len(a & b), len(a | b), len(a - b)))",
         lambda: "out.append([x ^ %d for x in range(%d, %d)])" % (a, b, b + 4),
         lambda: "acc = %d\nfor x in xs:\n    acc = max(acc + x, x)\nout.append(acc)" % b]
    parts = [p() for p in r.sample(P, r.randint(2, 4))]; use = "\n".join(parts); head = ("xs = %s\n" % xs if re.search(r"\bxs\b", use) else "") + ("words = %s\n" % ws if re.search(r"\bwords\b", use) else "")
    return head + "out = []\n" + "\n".join(parts) + "\nprint(*out)"

RULES = [  # functions of business code: source, a way to draw arguments, and the arguments that sit on the edges
    ("def shipping(weight, express):\n    if weight <= {a}:\n        fee = {b}\n    elif weight <= {c}:\n        fee = {d}\n    else:\n        fee = {d} + (weight - {c}) * 2\n    return fee * 2 if express else fee", lambda r, k: (r.choice([k["a"], k["a"] + 1, k["c"], k["c"] + 1, r.randint(1, 60)]), r.random() < .4)),
    ("def page(items, number, size={a}):\n    start = (number - 1) * size\n    end = start + size\n    return items[start:end]", lambda r, k: (list(range(r.randint(0, 14))), r.randint(1, 4))),
    ("def clamp(value, low={b}, high={c}):\n    if value < low:\n        return low\n    if value > high:\n        return high\n    return value", lambda r, k: (r.choice([k["b"], k["c"], k["b"] - 1, k["c"] + 1, r.randint(-5, 60)]),)),
    ("def overlaps(start_a, end_a, start_b, end_b):\n    return start_a < end_b and start_b < end_a", lambda r, k: r.choice([(1, 5, 5, 9), (1, 5, 4, 9), (6, 9, 1, 6), (2, 3, 1, 9), (1, 2, 7, 8), (4, 8, 4, 8)])),
    ("def discount(total, member):\n    if member and total >= {c}:\n        rate = {b}\n    elif member or total >= {c} * 2:\n        rate = {a}\n    else:\n        rate = 0\n    return total - total * rate // 100", lambda r, k: (r.choice([k["c"], k["c"] - 1, k["c"] * 2, k["c"] * 2 - 1, r.randint(1, 200)]), r.random() < .5)),
    ("def retry_delay(attempt, base={a}, limit={c}):\n    delay = base * 2 ** (attempt - 1)\n    return min(delay, limit)", lambda r, k: (r.randint(1, 6),)),
    ("def is_leap(year):\n    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)", lambda r, k: (r.choice([1900, 2000, 2023, 2024, 2100, 2025, 1996]),)),
    ("def longest_run(values):\n    best = run = 0\n    previous = None\n    for v in values:\n        run = run + 1 if v == previous else 1\n        best = max(best, run)\n        previous = v\n    return best", lambda r, k: ([r.randint(1, 2) for _ in range(r.randint(0, 6))],)),
    ("def median(values):\n    ordered = sorted(values)\n    middle = len(ordered) // 2\n    if len(ordered) % 2 == 1:\n        return ordered[middle]\n    return (ordered[middle - 1] + ordered[middle]) / 2", lambda r, k: ([r.randint(0, 20) for _ in range(r.randint(1, 6))],)),
    ("def dedupe(values):\n    seen = []\n    for v in values:\n        if v not in seen:\n            seen.append(v)\n    return seen", lambda r, k: ([r.randint(1, 4) for _ in range(r.randint(0, 6))],)),
    ("def seats_left(booked, capacity={c}, reserve={b}):\n    free = capacity - reserve - sum(booked)\n    if free < 0:\n        return 0\n    return free", lambda r, k: ([r.randint(1, k["c"] // 2) for _ in range(r.randint(0, 4))],)),
    ("def passes(scores, needed={a}, mark={c}):\n    good = 0\n    for s in scores:\n        if s >= mark:\n            good += 1\n    return good >= needed", lambda r, k: ([r.choice([k["c"], k["c"] - 1, k["c"] + 1, 0]) for _ in range(r.randint(1, 6))],)),
    ("def split_bill(cents, people):\n    share = cents // people\n    extra = cents % people\n    return [share + 1 if i < extra else share for i in range(people)]", lambda r, k: (r.randint(1, 40), r.randint(1, 5))),
    ("def moving_sum(values, window={a}):\n    out = []\n    for i in range(len(values) - window + 1):\n        out.append(sum(values[i:i + window]))\n    return out", lambda r, k: ([r.randint(0, 9) for _ in range(r.randint(1, 7))],)),
    ("def can_refund(days, opened, member):\n    limit = {c} if member else {a} * 5\n    return days <= limit and not opened", lambda r, k: (r.choice([k["c"], k["c"] + 1, k["a"] * 5, k["a"] * 5 + 1, 1]), r.random() < .4, r.random() < .5)),
    ("def bin_search(values, target):\n    low, high = 0, len(values) - 1\n    while low <= high:\n        mid = (low + high) // 2\n        if values[mid] == target:\n            return mid\n        if values[mid] < target:\n            low = mid + 1\n        else:\n            high = mid - 1\n    return -1", lambda r, k: (sorted(r.sample(range(1, 30), r.randint(1, 7))), r.randint(1, 30))),
]
def suite(r):
    """A function, one changed version, and tests that hold for the first -> (source, changed source, kind, tests, caught)."""
    src, draw = r.choice(RULES); a = r.randint(2, 5); k = {"a": a, "b": r.randint(1, 9), "c": a + r.randint(6, 40), "d": r.randint(10, 20)}; src = re.sub(r"\{([abcd])\}", lambda m: str(k[m.group(1)]), src); E = edits(src); e = r.choice(E); bad = edit(src, e)
    name = re.match(r"def (\w+)", src).group(1); T = []
    for _ in range(12):
        z = draw(r, k); call = "%s(%s)" % (name, ", ".join(map(repr, z))); v = run_own(src + "\nprint(repr(%s))" % call.replace("True", "True"))
        if call not in [t[0] for t in T] and v is not None and not v.endswith("Error"): T.append((call, v))
        if len(T) == r.choice([2, 3, 4, 5]): break
    if len(T) < 2: return None
    tests = "\n".join("assert %s == %s" % t for t in T); w = run_own(bad + "\n" + tests + "\nprint('passed')", 6000); return src, bad, e[3], tests, w != "passed"

class FS(dict):
    """A folder as {path: content}, enough of rm, mv, cp, find and redirection to follow a short script."""
    def glob(self, p):
        if "*" not in p: return [p] if p in self or self.isdir(p) else []
        q = glob_re(p); names = set(self) | {"/".join(f.split("/")[:i]) for f in self for i in range(1, f.count("/") + 1)}; return sorted(n for n in names if q.match(n) and not os.path.basename(n).startswith("."))
    def isdir(self, p): return p in ("", ".") or any(f.startswith(p.rstrip("/") + "/") for f in self) or p in getattr(self, "dirs", set())
    def run(self, c):
        w = c.split(); k = w[0]
        if k == "rm":
            rec = any(x.startswith("-") and "r" in x for x in w[1:])
            for p in w[1:]:
                if p.startswith("-"): continue
                for t in self.glob(p.rstrip("/")):
                    if self.isdir(t):
                        if rec: [self.pop(f) for f in list(self) if f.startswith(t + "/")]; self.dirs.discard(t)
                    else: self.pop(t, None)
        elif k in ("mv", "cp"):
            src = [t for p in w[1:-1] if not p.startswith("-") for t in self.glob(p.rstrip("/"))]; dst = w[-1].rstrip("/"); folder = self.isdir(dst)
            if len(src) > 1 and not folder: return
            for t in src:
                to = dst + "/" + os.path.basename(t) if folder else dst
                if t == to: continue
                if self.isdir(t):
                    if k == "cp" and "-r" not in w: continue
                    for f in [f for f in self if f.startswith(t + "/")]: self[to + f[len(t):]] = self[f] if k == "cp" else self.pop(f)
                else: self[to] = self[t] if k == "cp" else self.pop(t)
        elif k == "find":
            q = glob_re(w[w.index("-name") + 1].strip("'")); d = w[1].rstrip("/"); deep = int(w[w.index("-maxdepth") + 1]) if "-maxdepth" in w else 99
            for f in list(self):
                rel = f if d == "." else f[len(d) + 1:] if f.startswith(d + "/") else None
                if rel is not None and q.match(os.path.basename(f)) and rel.count("/") + 1 <= deep: self.pop(f)
        elif k == "mkdir": self.dirs.add(w[-1])
        elif k == ">": self[w[1]] = "(empty)"
        elif k == "echo": self[w[-1]] = (self.get(w[-1], "") if ">>" in w else "") + "+" + w[1]
def shell(r):
    names = r.sample("app main notes report data users orders index config backup summary draft invoice".split(), 6); exts = r.sample(["log", "txt", "csv", "json", "bak", "tmp", "py", "md"], 4); dirs = r.sample(["src", "docs", "build", "logs", "data", "archive"], 3); F = FS(); F.dirs = set()
    for i in range(r.randint(7, 10)):
        d = r.choice(["", "", dirs[0] + "/", dirs[1] + "/", dirs[2] + "/", dirs[0] + "/old/"]); F.setdefault(d + r.choice(names) + "." + r.choice(exts), "v%d" % i)
    start = dict(F); C = []; fs = lambda: sorted(F)
    for _ in range(r.randint(2, 4)):
        if len(F) < 2: break
        f, g = r.choice(fs()), r.choice(fs()); e = f.rsplit(".", 1)[1]; d = r.choice(dirs); k = r.randrange(11)
        c = ["rm *.%s" % e, "rm %s" % f, "rm -r %s" % d, "mv %s %s" % (f, g), "cp %s %s" % (f, g), "find . -name '*.%s' -delete" % e, "mv *.%s %s/" % (e, d), "cp %s %s/" % (f, d), "find %s -maxdepth 1 -name '*.%s' -delete" % (d, e), "rm -rf %s/*" % d, "mkdir -p %s && mv %s %s/" % ("save", f, "save")][k]
        if ("mv *" in c or re.match(r"(?:cp|find d|find [a-z])", c) and k in (7, 8)) and not F.isdir(d): continue
        if k in (3, 4) and f == g: continue
        for p in c.split(" && "): F.run(p)
        C.append(c)
    if len(C) < 2: return None
    gone = [f for f in start if start[f] not in F.values()]; keep = [f for f in start if start[f] in F.values()]; touched = [f for f in keep if f not in F or F[f] != start[f] or any(re.search(r"\b%s\b" % re.escape(f.rsplit(".", 1)[1]), c) for c in C)] or keep
    pick = gone if r.random() < .5 else touched
    if not pick: return None
    f = r.choice(sorted(pick)); return sorted(start), C, f, f in keep, sorted(k for k, v in F.items() if v == start[f])

def gitplay(r):
    """Branches as sets of changes. merge is a three-way merge: a side that changed since the common ancestor wins."""
    feats = r.sample(["login page", "tax rounding", "export button", "retry limit", "search index", "date format", "price cache", "audit log", "dark theme", "upload check"], 6); V = {0: (frozenset(), ())}; B = {"main": 0}; cur = "main"; T, of = [], {}; add = lambda s, p: (V.__setitem__(len(V), (frozenset(s), tuple(p))), len(V) - 1)[1]
    def up(c):
        s, q = {c}, [c]
        while q: q2 = [p for x in q for p in V[x][1] if p not in s]; s.update(q2); q = q2
        return s
    def commit(f): B[cur] = add(V[B[cur]][0] | {f}, [B[cur]]); of[f] = (B[cur], cur); T.append('git commit -m "Add %s"' % f)
    for _ in range(r.randint(6, 10)):
        done = [f for f in of if f in V[B[cur]][0]]; k = r.random(); left = [f for f in feats if f not in of]
        if k < .36 and left: commit(left[0])
        elif k < .5 and len(B) < 3: n = r.choice([b for b in ("feature", "release", "hotfix") if b not in B]); B[n] = B[cur]; cur = n; T.append("git switch -c " + n)
        elif k < .66 and len(B) > 1: cur = r.choice(sorted(set(B) - {cur})); T.append("git switch " + cur)
        elif k < .82 and len(B) > 1:
            o = r.choice(sorted(set(B) - {cur})); a, b = B[cur], B[o]
            if b in up(a): continue
            if a in up(b): B[cur] = b; T.append("git merge " + o); continue
            m = max(up(a) & up(b)); x, y, z = V[m][0], V[a][0], V[b][0]; B[cur] = add({f for f in y | z | x if (((f in z) if (f in y) == (f in x) else (f in y)))}, [a, b]); T.append("git merge " + o)
        elif k < .92 and done: f = r.choice(sorted(done)); B[cur] = add(V[B[cur]][0] - {f}, [B[cur]]); T.append('git revert <commit "Add %s">' % f)
        elif len(V[B[cur]][1]) == 1 and B[cur] and T and T[-1].startswith("git commit"): B[cur] = V[B[cur]][1][0]; T.append("git reset --hard HEAD~1")
        else:
            miss = [f for f in of if f not in V[B[cur]][0]]
            if miss: f = r.choice(sorted(miss)); B[cur] = add(V[B[cur]][0] | {f}, [B[cur]]); T.append('git cherry-pick <commit "Add %s">' % f)
    if len(of) < 2 or len(B) < 2 or not any("merge" in t or "cherry" in t for t in T): return None
    f, b = r.choice(sorted(of)), r.choice(sorted(B)); return T, f, b, f in V[B[b]][0]

REPO = "https://github.com/naturalintell/instinctbench"
@source("instinctbench-programs", "software", "InstinctBench (programs written and run by the code in this file)", "Apache-2.0", REPO + "/blob/main/LICENSE", REPO, "No downloaded code: small programs, test suites and command scripts that a seeded generator writes. The results are what they do when run. The shell and git simulators were compared with /bin/sh and git.")
def _(get):
    for i in range(16000):
        r = rng("program", i); c = program(r); v = run_own(c)
        if v is None or not 1 <= len(v) <= 160 or v.endswith("Error"): continue
        W = []
        for e in r.sample(E, min(24, len(E))) if (E := edits(c)) else []:
            try: w = run_own(edit(c, e))
            except (SyntaxError, ValueError): continue
            if w and w != v and w not in W and len(w) <= 200 and not w.endswith("Error"): W.append(w)
        if len(W) >= 3: yield {"kind": "program", "i": i, "text": c, "answer": v, "extra": json.dumps(W[:5])}
    seen = defaultdict(Counter)
    for i in range(48000):
        z = suite(rng("suite", i))
        if not z: continue
        c = seen[z[0].split("(")[0], re.sub(r"\d\d+", "N", " ".join(l for l in z[1].split("\n") if l not in z[0].split("\n")))]     # the same mistake has to be caught about as often as missed
        if c[z[4]] > c[not z[4]] + 1: continue
        c[z[4]] += 1; yield {"kind": "suite", "i": i, "text": json.dumps(z[:2]), "answer": "yes" if z[4] else "no", "extra": json.dumps([z[2], z[3]])}
    for i in range(14000):
        z = shell(rng("shell", i))
        if z: yield {"kind": "shell", "i": i, "text": json.dumps(z[:3]), "answer": "yes" if z[3] else "no", "extra": json.dumps(z[4])}
    for i in range(60000):
        z = gitplay(rng("git", i))
        if z: yield {"kind": "git", "i": i, "text": json.dumps(z[:3]), "answer": "yes" if z[3] else "no", "extra": "[]"}
OWNP = ["instinctbench-programs"]; HERE = REPO + "/blob/main/instinctbench/sectors/software.py"
def own(kind): return rows("select * from {instinctbench-programs} where kind='%s' order by i" % kind)
@family("program_output", "code-behaviour", "choice", "arithmetic", "compute", "What does this Python 3 program print?", {}, "The program was run. Wrong options are what the program prints after one operator, constant or condition is changed.", OWNP, cap=9000, decision="Predict what a piece of code does before running it")
def _():
    for x in own("program"): o, l = lettered(rng("po", x["i"]), x["answer"], json.loads(x["extra"])); yield Cand("program:%d" % x["i"], x["text"], l, o, "program-%d" % x["i"], HERE, {"printed": x["answer"]})
@family("tests_catch_the_bug", "tests-ci", "noul", "arithmetic", "compute", "A mistake was put into the function. Does at least one of these tests fail on the changed version?", {"yes": "Yes: the tests catch it.", "no": "No: every test still passes."},
        "The tests were run against the changed version. They all pass on the original.", OWNP, numeric=True, balance=1.0, cap=8000, decision="Tell whether the tests are good enough to rely on")
def _():
    for x in own("suite"):
        (a, b), (k, t) = json.loads(x["text"]), json.loads(x["extra"]); yield Cand("suite:%d" % x["i"], "ORIGINAL\n%s\n\nCHANGED VERSION\n%s\n\nTESTS\n%s" % (a, b, t), x["answer"], None, "suite-%d" % x["i"], HERE, {"change": k, "a_test_failed": x["answer"]})
@family("file_survives_commands", "config-operations", "noul", "arithmetic", "compute", "After these shell commands have run in this order, does the original content of the named file still exist somewhere in the folder?", {"yes": "Yes: it is still there, under its old name or a new one.", "no": "No: it was deleted or overwritten."},
        "Computed by code that follows the commands on the files shown. The same code was compared with a real shell on 230 scripts and never differed.", OWNP, balance=1.0, cap=8000, decision="Decide whether a command is safe to run")
def _():
    for x in own("shell"):
        F, C, f = json.loads(x["text"]); yield Cand("shell:%d" % x["i"], "FILES (each with its own content)\n%s\n\nCOMMANDS, run in this folder\n%s\n\nFILE ASKED ABOUT\n%s" % ("\n".join(F), "\n".join(C), f), x["answer"], None, "shell-%d" % x["i"], HERE, {"unchanged_files_at_the_end": json.loads(x["extra"])})
@family("change_is_on_branch", "config-operations", "noul", "arithmetic", "compute", "At the end, does the named branch contain the named change? Each commit adds one new file with the name in its message.", {"yes": "Yes: the file is on that branch.", "no": "No: the file is not on that branch."},
        "Computed by code that follows the commands. Merges are three-way merges. The same code was compared with git on 72 histories and never differed.", OWNP, balance=1.0, cap=8000, decision="Tell whether a fix is in the release branch")
def _():
    for x in own("git"): T, f, b = json.loads(x["text"]); yield Cand("git:%d" % x["i"], "The repository starts with one empty commit on main.\n\n%s\n\nCHANGE: %s\nBRANCH: %s" % ("\n".join(T), f, b), x["answer"], None, "git-%d" % x["i"], HERE, {"answer": x["answer"]})

# ------------------------------------------------------------------ data and SQL
TEAMS = "Platform Payments Search Mobile Data Identity".split()
def tables(r, P):
    """A few support cycles of real products, and a small table of the teams that use them (partly made up)."""
    ks = r.sample(sorted(P), r.randint(3, 4)); R = []
    for k in ks: R += r.sample(P[k], min(len(P[k]), r.randint(2, 4)))
    R = R[:10]; r.shuffle(R); T = [(R[0][0], r.choice(TEAMS))]
    for k in ks:
        for _ in range(r.choice([0, 1, 1, 2])): T.append((k, r.choice(TEAMS)))
    if r.random() < .35: T.append((None, r.choice(TEAMS)))
    T = list(dict.fromkeys(T)); r.shuffle(T); return R, T
def show(name, cols, R): return "%s\n%s\n%s" % (name, " | ".join(cols), "\n".join(" | ".join("NULL" if v is None else str(v) for v in x) for x in R))
def query(R, T, qs):
    c = sqlite3.connect(":memory:"); c.execute("create table cycles(product text, version text, released text, support_ends text, lts integer)"); c.execute("create table teams(product text, team text)"); c.executemany("insert into cycles values(?,?,?,?,?)", R); c.executemany("insert into teams values(?,?)", T); out = []
    for q in qs:
        try: out.append(c.execute(q).fetchall())
        except sqlite3.Error: out.append(None)
    c.close(); return out
def products():
    P = defaultdict(list)
    for x in rows("select * from {endoflife-date} where released is not null order by key,cycle"): P[x["product"]].append((x["product"], x["cycle"], str(x["released"]), str(x["eol"]) if x["eol"] else None, int(bool(x["lts"]))))
    return {k: v for k, v in P.items() if len(v) >= 3 and len(k) < 26 and re.fullmatch(r"[\w .+#-]+", k)}
def cell(v): return "no rows" if not v else "\n".join(", ".join("NULL" if z is None else str(z) for z in t) for t in v).replace("\n", "; ")
def asks(r, R):
    """[query, the queries that a hasty reader takes it for]"""
    d = r.choice(sorted({x[2] for x in R})); e = r.choice(sorted({x[3] for x in R if x[3]} or {d})); k = r.randint(1, 2); t = r.choice(TEAMS); n = r.randint(1, 2)
    return r.choice([
        ["SELECT COUNT(*) FROM cycles WHERE support_ends > '%s'" % e, "SELECT COUNT(*) FROM cycles WHERE support_ends >= '%s'" % e, "SELECT COUNT(*) FROM cycles WHERE support_ends > '%s' OR support_ends IS NULL" % e, "SELECT COUNT(*) FROM cycles WHERE support_ends <= '%s'" % e],
        ["SELECT COUNT(support_ends) FROM cycles", "SELECT COUNT(*) FROM cycles", "SELECT COUNT(DISTINCT product) FROM cycles", "SELECT COUNT(*) FROM cycles WHERE support_ends IS NULL"],
        ["SELECT COUNT(*) FROM cycles WHERE NOT (support_ends <= '%s' OR lts = 1)" % e, "SELECT COUNT(*) FROM cycles WHERE (support_ends > '%s' OR support_ends IS NULL) AND lts = 0" % e, "SELECT COUNT(*) FROM cycles WHERE support_ends > '%s'" % e, "SELECT COUNT(*) FROM cycles WHERE lts = 0"],
        ["SELECT product, COUNT(*) FROM cycles WHERE released >= '%s' GROUP BY product HAVING COUNT(*) >= %d ORDER BY product" % (d, k), "SELECT product, COUNT(*) FROM cycles GROUP BY product HAVING COUNT(*) >= %d ORDER BY product" % k, "SELECT product, COUNT(*) FROM cycles WHERE released > '%s' GROUP BY product ORDER BY product" % d, "SELECT product, COUNT(*) FROM cycles WHERE released >= '%s' GROUP BY product HAVING COUNT(*) > %d ORDER BY product" % (d, k)],
        ["SELECT COUNT(*) FROM cycles c JOIN teams t ON t.product = c.product", "SELECT COUNT(*) FROM cycles", "SELECT COUNT(DISTINCT c.product || c.version) FROM cycles c JOIN teams t ON t.product = c.product", "SELECT COUNT(*) FROM cycles c LEFT JOIN teams t ON t.product = c.product", "SELECT COUNT(*) FROM teams"],
        ["SELECT COUNT(DISTINCT product) FROM cycles WHERE product NOT IN (SELECT product FROM teams)", "SELECT COUNT(DISTINCT product) FROM cycles WHERE product NOT IN (SELECT product FROM teams WHERE product IS NOT NULL)", "SELECT COUNT(*) FROM cycles WHERE product NOT IN (SELECT product FROM teams WHERE product IS NOT NULL)", "SELECT COUNT(DISTINCT product) FROM cycles", "SELECT COUNT(DISTINCT product) FROM cycles WHERE product IN (SELECT product FROM teams)"],
        ["SELECT product, version FROM cycles ORDER BY released DESC LIMIT 1 OFFSET %d" % n, "SELECT product, version FROM cycles ORDER BY released DESC LIMIT 1", "SELECT product, version FROM cycles ORDER BY released LIMIT 1 OFFSET %d" % n, "SELECT product, version FROM cycles ORDER BY released DESC LIMIT 1 OFFSET %d" % (n + 1), "SELECT product, version FROM cycles ORDER BY version DESC LIMIT 1"],
        ["SELECT c.version FROM cycles c WHERE c.released = (SELECT MAX(released) FROM cycles WHERE product = c.product) AND c.product = '%s'" % R[0][0], "SELECT version FROM cycles WHERE product = '%s' ORDER BY released LIMIT 1" % R[0][0], "SELECT version FROM cycles ORDER BY released DESC LIMIT 1", "SELECT version FROM cycles WHERE product = '%s' ORDER BY support_ends DESC LIMIT 1" % R[0][0], "SELECT version FROM cycles WHERE product <> '%s' ORDER BY released DESC LIMIT 1" % R[0][0]],
        ["SELECT COUNT(*) FROM (SELECT product, ROW_NUMBER() OVER (PARTITION BY product ORDER BY released DESC) AS n, support_ends FROM cycles) WHERE n = 1 AND support_ends IS NOT NULL", "SELECT COUNT(DISTINCT product) FROM cycles", "SELECT COUNT(*) FROM cycles WHERE support_ends IS NOT NULL", "SELECT COUNT(DISTINCT product) FROM cycles WHERE support_ends IS NULL", "SELECT COUNT(*) FROM cycles"],
        ["SELECT SUM(CASE WHEN lts = 1 THEN 1 WHEN support_ends IS NULL THEN 2 ELSE 0 END) FROM cycles", "SELECT SUM(lts) FROM cycles", "SELECT SUM(CASE WHEN support_ends IS NULL THEN 2 ELSE lts END) FROM cycles", "SELECT SUM(CASE WHEN support_ends IS NULL THEN 1 ELSE 0 END) FROM cycles", "SELECT COUNT(*) FROM cycles"],
        ["SELECT product, MAX(COALESCE(support_ends, '9999-12-31')) FROM cycles GROUP BY product ORDER BY 2 DESC, 1 LIMIT 1", "SELECT product, MAX(support_ends) FROM cycles GROUP BY product ORDER BY 2 DESC, 1 LIMIT 1", "SELECT product, MIN(COALESCE(support_ends, '9999-12-31')) FROM cycles GROUP BY product ORDER BY 2, 1 LIMIT 1", "SELECT product, MAX(released) FROM cycles GROUP BY product ORDER BY 2 DESC, 1 LIMIT 1", "SELECT product, MAX(COALESCE(support_ends, '9999-12-31')) FROM cycles GROUP BY product ORDER BY 2 DESC, 1 DESC LIMIT 1"]])
def dbstate(R, T, q): return "%s%s\n\n%s" % (show("TABLE cycles", ("product", "version", "released", "support_ends", "lts"), R), "\n\n" + show("TABLE teams", ("product", "team"), T) if "teams" in q else "", q)
@family("sql_query_result", "data-sql", "choice", "arithmetic", "compute", "What does this query return on the data shown?", {}, "The query was run with SQLite on the rows shown. The rows are real product releases; the team table is made up. Wrong options are the results of similar queries, such as one that forgets NULL.", ["endoflife-date"], cap=9000, decision="Check a query before trusting its number")
def _():
    P = products()
    for i in range(16000):
        r = rng("sql", i); R, T = tables(r, P); Q = asks(r, R); V = [cell(v) if v is not None else None for v in query(R, T, Q)]; right = V[0]
        if right is None or len(right) > 160: continue
        w = [v for v in dict.fromkeys(V[1:]) if v and v != right]
        if re.fullmatch(r"\d+", right): w += [str(int(right) + z) for z in r.sample([1, 2, 3, -1], 4) if int(right) + z >= 0 and str(int(right) + z) not in w]
        if len(w) < 3: continue
        o, l = lettered(r, right, w[:5]); yield Cand("sql:%d" % i, dbstate(R, T, "QUERY\n" + Q[0]), l, o, "sql-%d" % i, "https://endoflife.date/", {"result": right})
def pairs(r, R):
    d = sorted({x[2] for x in R}); a, b = sorted(r.sample(d, 2)) if len(d) > 1 else (d[0], d[0]); e = r.choice(sorted({x[3] for x in R if x[3]} or {a})); t = r.choice(TEAMS); p = r.choice(R)[0]
    return r.choice([
        ("SELECT COUNT(*) FROM cycles WHERE lts = %d" % r.randint(0, 1), None, "SELECT COUNT(support_ends) FROM cycles WHERE lts = %d"),
        ("SELECT product, version FROM cycles WHERE support_ends <> '%s'" % e, None, "SELECT product, version FROM cycles WHERE support_ends <> '%s' OR support_ends IS NULL" % e),
        ("SELECT product, version FROM cycles WHERE NOT (support_ends < '%s')" % e, None, "SELECT product, version FROM cycles WHERE support_ends >= '%s'" % e),
        ("SELECT DISTINCT product FROM cycles WHERE product NOT IN (SELECT product FROM teams)", None, "SELECT DISTINCT product FROM cycles c WHERE NOT EXISTS (SELECT 1 FROM teams t WHERE t.product = c.product)"),
        ("SELECT c.version FROM cycles c LEFT JOIN teams t ON t.product = c.product AND t.team = '%s'" % t, None, "SELECT c.version FROM cycles c LEFT JOIN teams t ON t.product = c.product WHERE t.team = '%s'" % t),
        ("SELECT c.version FROM cycles c LEFT JOIN teams t ON t.product = c.product WHERE t.team = '%s'" % t, None, "SELECT c.version FROM cycles c JOIN teams t ON t.product = c.product AND t.team = '%s'" % t),
        ("SELECT c.product, c.version FROM cycles c JOIN teams t ON t.product = c.product", None, "SELECT c.product, c.version FROM cycles c WHERE c.product IN (SELECT product FROM teams)"),
        ("SELECT version FROM cycles WHERE released BETWEEN '%s' AND '%s'" % (a, b), None, r.choice(["SELECT version FROM cycles WHERE released >= '%s' AND released < '%s'", "SELECT version FROM cycles WHERE released >= '%s' AND released <= '%s'"]) % (a, b)),
        ("SELECT version FROM cycles WHERE lts = 1 OR support_ends IS NULL AND released > '%s'" % a, None, r.choice(["SELECT version FROM cycles WHERE (lts = 1 OR support_ends IS NULL) AND released > '%s'", "SELECT version FROM cycles WHERE lts = 1 OR (support_ends IS NULL AND released > '%s')"]) % a),
        ("SELECT product FROM cycles WHERE lts = 1 UNION SELECT product FROM teams WHERE product IS NOT NULL", None, r.choice(["SELECT product FROM cycles WHERE lts = 1 UNION ALL SELECT product FROM teams WHERE product IS NOT NULL", "SELECT DISTINCT product FROM (SELECT product FROM cycles WHERE lts = 1 UNION ALL SELECT product FROM teams WHERE product IS NOT NULL)"])),
        ("SELECT product FROM cycles WHERE released > '%s' GROUP BY product HAVING COUNT(*) > 1" % a, None, "SELECT product FROM cycles GROUP BY product HAVING COUNT(*) > 1 AND MIN(released) > '%s'" % a),
        ("SELECT version FROM cycles WHERE product = '%s' ORDER BY released DESC LIMIT 1" % p, None, "SELECT version FROM cycles WHERE released = (SELECT MAX(released) FROM cycles WHERE product = '%s')" % p),
        ("SELECT product, COUNT(support_ends) FROM cycles GROUP BY product", None, "SELECT product, COUNT(*) FROM cycles WHERE support_ends IS NOT NULL GROUP BY product")])
@family("sql_queries_agree", "data-sql", "noul", "arithmetic", "compute", "Do both queries return the same rows on the data shown? The order of the rows does not matter, repeated rows do.", {"yes": "Yes: the same rows.", "no": "No: the results differ."},
        "Both queries were run with SQLite on the rows shown. The rows are real product releases; the team table is made up.", ["endoflife-date"], balance=1.0, cap=8000, decision="Accept a rewritten query")
def _():
    P = products()
    for i in range(16000):
        r = rng("sqp", i); R, T = tables(r, P); a, _, b = pairs(r, R); b = b % int(a[-1]) if "lts = %d" in b else b
        if r.random() < .5: a, b = b, a
        x, y = query(R, T, [a, b])
        if x is None or y is None: continue
        yield Cand("sqp:%d" % i, dbstate(R, T, "QUERY 1\n%s\n\nQUERY 2\n%s" % (a, b)), "yes" if sorted(map(repr, x)) == sorted(map(repr, y)) else "no", None, "sqp-%d" % i, "https://endoflife.date/", {"result_1": cell(x)[:200], "result_2": cell(y)[:200]})

@family("migration_before_or_after_deploy", "data-sql", "choice", "publisher_field", "classify", "GitLab updates its database without downtime: the old application code still runs during the first step. When does this migration run?", {"before": "Before the new code is deployed", "after": "After the new code is deployed (post-deployment migration)"},
        "The folder in which GitLab keeps the migration: db/migrate runs before the new code, db/post_migrate after it.", ["gitlab-migrations"], balance=1.0, decision="Order the steps of a deploy")
def _():
    for x in rows("select * from {gitlab-migrations}"):
        c = re.sub(r"(?m)^# frozen_string_literal.*\n+|^\s*DOWNTIME = false\n+|^\s*milestone .*\n|^\s*# See https?://.*\n(?:\s*#.*\n)*|^\s*# (?:for more information|Set this constant|When using|To disable|Configure the|comments).*\n", "", x["code"]); c = re.sub(r"(?i)post[-_ ]?(?:deploy(?:ment)?|migrat\w*)", "...", c); c = clean_code(LINKS.sub("[link]", c), 1800)
        if len(c) > 100: yield Cand(x["file"], c, "before" if x["phase"] == "migrate" else "after", None, x["file"], "https://github.com/gitlabhq/gitlabhq/blob/%s/db/%s/%s" % (x["tag"], x["phase"], x["file"]), {"project": "gitlab-foss", "licence": "MIT Expat", "folder": "db/" + x["phase"], "tag": x["tag"]}, "", "-".join(re.match(r"((?:19|20)\d\d)(\d\d)(\d\d)", x["file"]).groups()) if re.match(r"(?:19|20)\d{6}", x["file"]) else "")
def clean_code(c, n): c = re.sub(r"\n{3,}", "\n\n", c).strip(); return c if len(c) <= n else c[:n].rsplit("\n", 1)[0] + "\n[...]"

# ------------------------------------------------------------------ packages, licences and releases
SC = "scancode-licence-rules"; scurl = lambda x: "https://github.com/aboutcode-org/scancode-toolkit/blob/develop/src/licensedcode/data/%s/%s" % ("licenses" if x["kind"] == "licence" else "rules", x["file"])
def holder(s):
    """Hides who holds the copyright: often a private person."""
    return re.sub(r"(?im)(\bcopyright\b[ \t]*(?:\(c\)|©|&copy;)?[ \t]*(?:\[?(?:19|20|y)[\dyx]{2,3}\]?[ ,–-]*)+)(?:by )?[A-Z][^\n.,;<(]{2,60}", r"\1[name]", private(s))
def licence_names(): return {x["expression"]: x for x in rows("select * from {%s} where kind='licence' and not deprecated" % SC)}
@family("licence_of_notice", "packages-licences", "choice", "publisher_field", "match", "Which licence does this notice give?", {}, "The licence that ScanCode's reviewers recorded for the notice, collected from real source files. Wrong options are the licences with the closest names, such as another version of the same licence.", [SC], cap=12000, decision="Record the licence of a file in a dependency")
def _():
    N = licence_names(); ks = sorted(k for k, v in N.items() if v["short_name"] and v["category"] in ("Permissive", "Copyleft", "Copyleft Limited", "Public Domain", "Non-Commercial")); used = Counter()
    near = functools.lru_cache(None)(lambda k: sorted((q for q in ks if q != k), key=lambda q: (-(len(os.path.commonprefix([k, q])) >= 3) - (len(os.path.commonprefix([k, q])) / 40), abs(len(q) - len(k)), q))[:9])
    for x in sorted(rows("select * from {%s} where type='is_license_notice' and not deprecated and length(text) between 80 and 1400" % SC), key=lambda x: h("ln", x["file"])):
        k = x["expression"]
        if k not in ks or used[k] >= 260 or re.search(r"(?i)spdx-license-identifier", x["text"]): continue
        used[k] += 1; r = rng("ln2", x["file"]); w = [N[q]["short_name"] for q in near(k)]; w = [q for q in dict.fromkeys(w) if q != N[k]["short_name"]]; w = w[:3] + r.sample(w[3:], min(2, len(w[3:])))
        if len(w) < 4: continue
        o, l = lettered(r, N[k]["short_name"], w); yield Cand(x["file"], holder(clean(x["text"], 1400)), l, o, x["file"], scurl(x), {"licence_key": k, "spdx": N[k]["spdx"]})
CAT = {"Permissive": ("permissive", "Permissive: any use, only notices have to be kept"), "Copyleft": ("copyleft", "Copyleft: a program that includes it must be offered with source under the same terms"), "Copyleft Limited": ("weak_copyleft", "Limited copyleft: changes to this code must be shared, but not the program that links to it"), "Proprietary Free": ("free_proprietary", "Proprietary but free of charge, under the owner's own terms"), "Commercial": ("commercial", "Commercial: needs a paid or negotiated licence"), "Non-Commercial": ("non_commercial", "For non-commercial use only")}
TERMS = re.compile(r"(?i)\byou (?:may|must|shall|can|agree)\b|\bmay not\b|provided that|\bpermitted\b|permission|without (?:fee|charge)|free of charge|royalt|non-?commercial|commercial (?:use|purpose|advantage)|under the terms of this|same licen[sc]e|source code|corresponding source|\blink(?:ed|ing)\b|larger work|combined work|purchas|subscription|evaluation|redistribut|reverse engineer|sublicen[sc]e|internal (?:use|business)")
def core_terms(t, head=330, n=1950):
    """A licence text; from a long one the beginning and the passages that say most about what may and must be done, in their order."""
    t = re.sub(r"[ \t]+", " ", t.strip())
    if len(t) <= n: return t
    a = t[:head].rsplit(" ", 1)[0]; P = []
    for p in re.split(r"\n\s*\n|\n(?= ?\(?(?:\d{1,2}(?:\.\d+)*|[a-z])[.)] )", t[len(a):]):
        p = re.sub(r"\s+", " ", p).strip()
        while len(p) > 520: k = max(p.rfind(". ", 150, 520), p.rfind("; ", 150, 520)); k = k if k > 0 else p.rfind(" ", 0, 520); P.append(p[:k + 1].strip()); p = p[k + 1:].strip()
        P.append(p)
    S = [(len({m.lower() for m in TERMS.findall(p)}), -i) for i, p in enumerate(P) if len(p) > 60 and not re.search(r"(?i)^\W*(?:\(?\w{1,3}[.)] )?[\"“'][^\"”']{2,40}[\"”'] (?:means|shall mean|is defined)|warrant|liab|indemn", p)]; pick, size = [], len(a)
    for k, i in sorted(S, reverse=True):
        if k and size + len(P[-i]) + 7 <= n: pick.append(-i); size += len(P[-i]) + 7
    return "\n[...]\n".join([a] + [P[i] for i in sorted(pick)])
@family("licence_category", "packages-licences", "choice", "publisher_field", "classify", "Which kind of licence is this?", dict(CAT.values()), "The category that ScanCode's reviewers gave the licence. Texts filed only under a collective name are left out. A long text is shortened by code to its beginning and to the passages with most words on what may and must be done. The wording of the options is ours, after ScanCode's definitions.", [SC], cap=12000, decision="Decide whether a dependency may be used in a product")
def _():
    N = licence_names(); used = Counter()
    for x in sorted(rows("select * from {%s} where not deprecated and (kind='licence' or type='is_license_text') and length(text)>=250" % SC), key=lambda x: (x["kind"] != "licence", h("lc", x["file"]))):
        k = x["expression"]; c = (N.get(k) or {}).get("category")
        if c not in CAT or used[k] >= 25 or re.match(r"other-|generic-|unknown|free-unknown|commercial-license|proprietary-license|warranty", k or ""): continue          # collective names, under which very different texts are filed
        if re.search(r"(?i)\b(?:tel|phone|fax|telephone)\b *[:.]|e-?mail: *<?[\w.]+@", x["text"]): continue          # texts with somebody's contact details
        used[k] += 1; yield Cand("licence:" + k, holder(core_terms(x["text"])), CAT[c][0], None, x["file"], scurl(x), {"licence_key": k, "category": c})
@family("licences_fit_together", "packages-licences", "noul", "publisher_field", "classify", "May code under the second licence be included in a work that is distributed under the first?", {"yes": "Yes: the two fit together.", "no": "No: the terms of the second licence do not allow it."},
        "The compatibility matrix of the Open Source Automation Development Lab (OSADL), answers yes and no. OSADL calls the matrix work in progress and not legal advice. Pairs marked unknown or dependent on the case are left out.", ["osadl-licence-checklists"], balance=1.0, natural={"yes": .718, "no": .282}, decision="Decide whether a dependency may be added")
def _():
    for x in rows("select * from {osadl-licence-checklists} where answer in ('Yes','No')"):
        r = rng("os", x["leading"], x["other"]); plain = "Non-copyleft licenses such as" in x["why"]
        if plain and r.random() > .25: continue            # two permissive licences: a part of these is enough
        yield Cand("lead:" + x["leading"], "Licence of the work as a whole: %s\nLicence of the code to be included: %s" % (x["leading"], x["other"]), x["answer"].lower(), None, "%s|%s" % (x["leading"], x["other"]), "https://www.osadl.org/fileadmin/checklists/matrixseqexpl.json", {"answer": x["answer"], "explanation": x["why"][:500]})

vkey = lambda v: tuple(map(int, v.split(".")))
def releases():
    by = defaultdict(list)
    for x in rows("select * from {project-changelogs}"): by[x["repo"], x["path"]].append(x)
    return by
HEADS = re.compile(r"(?m)^\s*(?:#{1,6}.*|\*\*[^*\n]{3,40}\*\*:?|<.*>|[A-Z][\w ,&/]{2,40}:?\n?[-=]{3,}|[-=*]{3,}|:\w+: \*\*.*|\s*(?:Breaking|BREAKING)[ \w]*:?)\s*$"); TELLS = re.compile(r"(?i)\bBREAKING(?: CHANGES?)?\b:?|\b(?:semver-)?(?:major|minor|patch)(?: (?:changes?|release|version|bump))\b:?|💥|:boom:|⚠️?")
@family("next_version_number", "packages-licences", "score", "publisher_field", "classify", "Under semantic versioning, which part of the version number did the project raise for these changes?", {"0": "Patch (1.4.2 to 1.4.3): only fixes that change nothing for users", "1": "Minor (1.4.2 to 1.5.0): new functions, nothing that worked before breaks", "2": "Major (1.4.2 to 2.0.0): something that worked before may break"},
        "The version number of the release in the project's changelog. Version numbers, section headings and words such as \"breaking\" or \"minor\" are removed. Projects do not always follow the rule strictly.", ["project-changelogs"], balance=2.5, decision="Choose the version number of a release")
def _():
    for (repo, path), X in releases().items():
        V = sorted({vkey(x["version"]) for x in X})
        for x in X:
            v = vkey(x["version"])
            if v[0] == 0 or v == V[0] or v[0] > 1000: continue
            k = "0" if v[2] else "1" if v[1] else "2"; b = TELLS.sub("", HEADS.sub("", unlinked(x["body"]))); b = re.sub(r"\(?\[?#\d+\]?\)?|\(?\b[0-9a-f]{7,40}\b\)?|\bv?\d+\.\d+\.\d+\b", "", b); b = re.sub(r"(?m)^\s*(?:Released|Date)?:? ?\(?\d{4}-\d\d-\d\d\)?\s*$|\(\s*(?:,\s*)*\)|, closes\s*$", "", b); b = clean("\n".join(tidied(l) for l in b.split("\n")), 1300)
            b = CUT.sub("", re.sub(r"(?<!`)``(?!`)[ \t]*", "", b)); b = re.sub(r"\n{3,}", "\n\n", re.sub(r"(?m)^[ \t]*[-*+]?[ \t]*$\n?|(?<=\[)[ ,]+(?=\])", "", b)).strip()          # what cut links and commit ids leave: empty marks, brackets and bullets
            if re.search(r"(?i)\b(?:align|src|href)=|<br */?>|</?t[dr]\b", b): continue          # tables in HTML, of which only scraps are left
            if len(b) < 60 or len(re.findall(r"[a-z]{3,}", b)) < 8: continue
            yield Cand("%s:%s" % (repo, x["version"]), "Project: %s\n\nCHANGES\n%s" % (pname(repo), b), k, None, "%s@%s" % (repo, x["version"]), "https://github.com/%s/blob/HEAD/%s" % (repo, path), {"project": repo, "licence": x["licence"], "version": x["version"], "date": x["date"]}, "", x["date"])

PROFILE = re.compile(r"!?\[[^\]\n]{1,60}\]\((?:https?://(?:www\.)?(?:github|gitlab|twitter|x)\.com)?/(?:apps/)?[\w-]+(?:\[bot\])?/?\)|!?\[@[^\]\n]{1,60}\](?:\([^)\n]*\)|\[[^\]\n]*\])?|@user\b")
CREDIT = re.compile(r"(?i)\b(?:(?:many |special )?thanks|thank you|kudos|props to|courtesy of|contributed by|reported by|(?:patch|pr|fix|found|spotted) by|credits?(?: to)?|co-authored|made their first contribution|new contributors?)\b.*")
NAMED = re.compile(r"(?:\([^()]{2,48}\)|\b(?:by|via) (?:[A-Z][\w.'-]+|[\w-]*\d[\w-]*)(?: [A-Z][\w.'-]+){0,3}|\b(?:by|via|from|and)|[\[\](,;\\–—-]+)$")
def uncredited(l):
    l = CREDIT.sub("", l).rstrip(" \t.")
    for _ in range(4):
        k = NAMED.sub("", l).rstrip(" \t.")
        if k == l: break
        l = k
    return l
def unhandled(b):
    """Without the handles of contributors. Words of a language that start with an at sign, such as @media or @param, stay."""
    word = lambda w: w.lower() in MARKS or w.endswith("-") or w in ("JsonAdapter", "JsonClass", "charset", "php", "InternalExtensionOnly", "InternalAPI", "rules", "on")
    b = re.sub(r"(?im)^[ \t]*[-*+]?[ \t]*(?:issue|pr|patch|fix)s? by @.*$", "", b)
    b = re.sub(r"[ ,]*\([ ,]*@([A-Za-z\d][\w-]*)(?=[ ,)])[^()\n]*\)[ \t]*:?", lambda m: m.group(0) if word(m.group(1)) else "", b)
    b = re.sub(r"(?:\b(?:by|via|to|cc) )?(?<![\w/@.`])@([A-Za-z\d][\w-]{1,38})\b(?![/.(])", lambda m: m.group(0) if word(m.group(1)) else "", b)
    return re.sub(r"(?m)^([ \t]*[-*+])(?:[ \t]*[,:])+[ \t]*(?=\S)", r"\1 ", b)
def tidied(l):
    """A line without the brackets and joining words that a cut link or name leaves behind."""
    if re.fullmatch(r"[ \t]*(?:\[\][ \t]*)?:?[ \t]*|[ \t]*[-*+][ \t]+[A-Z][a-zà-ÿ'’-]+(?: [A-Z][\wà-ÿ.'’-]*){1,2}[ \t]*", l) or re.match(r"(?i)[ \t]*[-*+][ \t]*\w+ by[ \t]+in (?:regards to|pull)\b", l): return ""
    l = re.sub(r"[ \t]+\[[A-Z][a-zà-ÿ'’-]+(?: [A-Z][\wà-ÿ.'’-]*)+\]?(?:\[\])?[ \t]*$", "", l); l = re.sub(r"^([ \t]*[-*+][ \t]*)\[\][ \t]*:?[ \t]*", r"\1", l); l = re.sub(r"(?<=\])\[\](?=\W|$)|(?<!\w)\([ \t,;]*\)", "", l)
    while True:
        k = re.sub(r"(?:(?<=[ \t)])\[\]|[ \t]+(?:by|via|and)|[ \t,;]+)$", "", l); k = k[:-1] if k.endswith(")") and k.count(")") > k.count("(") else k
        if k == l: return l
        l = k
CREW = re.compile(r"(?im)^(#{1,6})[^\n]*\b(?:contributors?|committers|credits|thanks|thank you|acknowledge?ments)\b[^\n]*(?:\n(?!#)[^\n]*)*|^[^\n]*<img\b[^\n]*$")
def unlinked(b):
    """Markdown text without its links, and without the people whom changelogs name for a change: linked profiles, thanks, and a name in brackets at the end of a line."""
    b = re.sub(r"(?im)\bthanks (?:to )?(?:[^\n!]{1,400})! +[-–—:] +", "", b)          # "Thanks @a, @b! - Fix the bug": the change stands behind the names
    b = unhandled(LINKS.sub("", re.sub(r"!?\[([^\]\n]+)\]\([^)\n]*\)", r"\1", PROFILE.sub("", CREW.sub("", unnamed(b.replace("\r", ""))))))); b = re.sub(r"[(\[]*(?:[\w.-]{1,40}/[\w.-]{1,40})?#\d+[\])]*", "", b)
    return "\n".join(l if re.match(r"\s*(?:#|[-=*]{3,}\s*$)", l) else tidied(uncredited(tidied(l))) for l in b.split("\n"))
ENTRY = re.compile(r"(?m)^[ \t]*[-*+] +(\S.{28,400})$")
CUT = re.compile(r"(?im),?[ \t]*(?:\((?:fix(?:e[sd])?|close[sd]?|resolve[sd]?|see|refs?|issue|pr)?\b[^()\n]{0,12}|(?:\b(?:by|from|thanks to) )?\[name\]?)$")          # the start of a bracket whose link was cut
def entries(b):
    """The lines of a changelog entry, without links, numbers of pull requests and commit ids."""
    out = []
    for t in ENTRY.findall(re.sub(r"\n[ \t]{2,}(?![-*+ \t#]|\d+\.)", " ", unlinked(b))):
        t = re.sub(r"[(\[]*\s*(?:[\w.-]+/[\w.-]+)?#\d+[\])]*|[(\[]*\b[0-9a-f]{7,40}\b[\])]*|,? ?\b(?:closes|fixes|by|thanks)\b[ :]*(?:@\w+)?\s*$|\(\s*[,;]*\s*\)", "", t).replace("**", "").replace("`", ""); t = re.sub(r"^\[([\w./@ -]+)\](?=:| )", r"\1", re.sub(r"\s+", " ", t).strip(" .,;:\\(")).lstrip("["); t = tidied(t); t = CUT.sub("", t)
        if len(words(t)) >= 4 and len(t) <= 230 and not re.search(r"\b\d+\.\d+\.\d+\b", t): out.append(t)
    return list(dict.fromkeys(out))
@family("release_that_has_the_change", "packages-licences", "choice", "injected_error", "read", "A user asks which release brought this change. What does the changelog shown say?", {},
        "The release under which the project's own changelog lists the change. In about two of ten items code takes that line out of the text shown, and the right answer is that the changelog does not say. No other line shown is close to the change in its wording.", ["project-changelogs"], cap=12000, decision="Tell a user which version they need")
def _():
    for (repo, path), X in sorted(releases().items()):
        X = [(x, entries(x["body"])) for x in sorted(X, key=lambda x: vkey(x["version"]))]; X = [z for z in X if len(z[1]) >= 2]
        for i in range(0, len(X) - 3, 5):
            W = X[i:i + 5]
            if len(W) < 4: continue
            r = rng("rc", repo, path, i); seen = set()
            for k in range(3):
                j = r.randrange(len(W)); x, E = W[j]; t = r.choice(E)
                if t in seen or any(alike(t, q) >= .4 for n, (_, F) in enumerate(W) for q in F if (n, q) != (j, t)): continue
                seen.add(t); gone = r.random() < .19; part = []
                for n, (y, F) in enumerate(W):
                    F = [q for q in F if (n, q) != (j, t)]; m = r.randint(1, 5); G = r.sample(F, min(m, len(F)))
                    if n == j and not gone: G.insert(r.randrange(len(G) + 1), t); G = G[:1] + [q for q in G[1:] if q == t or r.random() < .85]
                    part.append("%s\n%s" % (y["version"], "\n".join("- " + q for q in G)))
                o = {"ABCDE"[n]: y["version"] for n, (y, _) in enumerate(W)}; o["none"] = "The changelog shown does not mention it"
                yield Cand("%s:%s" % (repo, x["version"]), "Project: %s\nChange: %s\n\nCHANGELOG (part)\n%s" % (pname(repo), re.sub(r"^[\w\-/@.,]{2,40}: ", "", t), "\n\n".join(reversed(part))), "none" if gone else "ABCDE"[j], o, "%s@%s" % (repo, x["version"]), "https://github.com/%s/blob/HEAD/%s" % (repo, path), {"project": repo, "licence": x["licence"], "release": x["version"], "line": t, "line_removed": gone}, "%s:%s:%d" % (repo, path, i), x["date"])

def spec(r, V):
    """A version requirement in npm's notation -> (text, test)."""
    v = r.choice(V); a, b, c = v; ge = lambda x: x >= v; k = r.randrange(9); w = max(r.choice(V), v); s = "%d.%d.%d" % v; t = "%d.%d.%d" % w
    if k in (0, 1, 2): top = (a + 1, 0, 0) if a else ((0, b + 1, 0) if b else (0, 0, c + 1)); return "^" + s, lambda x: v <= x < top
    if k == 3: return "~" + s, lambda x: v <= x < (a, b + 1, 0)
    if k == 4: return "%d.x" % a, lambda x: x[0] == a
    if k == 5: return ">=%s <%s" % (s, t), lambda x: v <= x < w
    if k == 6: return "%d.%d.x" % (a, b), lambda x: x[:2] == (a, b)
    if k == 7: return "%s - %s" % (s, t), lambda x: v <= x <= w
    p, q = spec(r, V), spec(r, V); return ("%s || %s" % (p[0], q[0]), lambda x: p[1](x) or q[1](x)) if "||" not in p[0] + q[0] else p
@family("version_installed", "packages-licences", "choice", "arithmetic", "compute", "Which version gets installed? The highest published version that meets the requirement is taken, under npm's rules: ^ allows changes to the right of the first number that is not zero, ~ allows patch changes, x stands for any number, a - b includes both ends, a space means and, || means or.", {}, "Computed by code from the list shown. The versions are real releases from the projects' changelogs; the requirement is written by code.", ["project-changelogs"], numeric=True, cap=8000, decision="Predict what a dependency update pulls in")
def _():
    for (repo, path), X in sorted(releases().items()):
        V = sorted({vkey(x["version"]) for x in X if vkey(x["version"])[0] < 1000}); lic = X[0]["licence"]
        if len(V) < 8: continue
        for i in range(110):
            r = rng("vi", repo, path, i); m = r.randint(0, max(0, len(V) - 30)); L = sorted(r.sample(V[m:m + 40], min(len(V[m:m + 40]), r.randint(8, 14)))); s, ok = spec(r, L); fit = [v for v in L if ok(v)]
            if not fit: continue
            right = fit[-1]; f = lambda v: "%d.%d.%d" % v; j = L.index(right); w = [L[-1]] + L[max(0, j - 2):j + 3] + [fit[0]] + [max([v for v in L if v[0] == right[0]])]; w = list(dict.fromkeys(f(v) for v in w if v != right))
            if len(w) < 3: continue
            shown = list(L); r.shuffle(shown); o, l = lettered(r, f(right), w[:5]); yield Cand("%s:%s" % (repo, i), "Package: %s\nPublished versions: %s\nRequirement: %s" % (pname(repo), ", ".join(map(f, shown)), s), l, o, "%s-%d" % (repo, i), "https://github.com/%s/blob/HEAD/%s" % (repo, path), {"project": repo, "licence": lic, "versions_that_fit": [f(v) for v in fit]})

@family("system_past_support", "packages-licences", "choice", "arithmetic", "compute", "On the day of the check, exactly one of these systems runs a version whose support had already ended. Which one?", {}, "Computed by code from the support dates shown, which are those that endoflife.date lists for the real products. The inventory is made up.", ["endoflife-date"], cap=8000, decision="Find the systems that no longer get security updates")
def _():
    P = defaultdict(list)
    for x in rows("select * from {endoflife-date} where released is not null and eol is not null order by key,cycle"): P[x["product"]].append(x)
    ks = sorted(k for k, v in P.items() if len(v) >= 3 and len(k) < 30); H = "web api auth billing mail search cache batch report edge build docs".split()
    for i in range(14000):
        r = rng("eol", i); day = datetime.date(r.randint(2019, 2026), r.randint(1, 12), r.randint(1, 28)); s = day.isoformat(); inv, tab = [], []
        for k in r.sample(ks, 9):
            live = [x for x in P[k] if str(x["released"]) <= s and str(x["eol"]) > s]; dead = [x for x in P[k] if str(x["eol"]) < s and str(x["eol"]) > (day - datetime.timedelta(days=900)).isoformat()]; want = dead if not any(v == "dead" for *_, v in inv) else live
            if not want or len(inv) == 5: continue
            x = r.choice(want); inv.append((k, x["cycle"], x["eol"], "dead" if want is dead else "live")); near = sorted(P[k], key=lambda y: abs(P[k].index(y) - P[k].index(x)))[:3]; tab += [(k, y["cycle"], str(y["eol"])) for y in near]
        if len(inv) < 5 or sum(v == "dead" for *_, v in inv) != 1: continue
        hosts = r.sample(H, 5); r.shuffle(inv); r.shuffle(tab); names = ["%s-%d" % (a, r.randint(1, 9)) for a in hosts]; j = next(n for n, z in enumerate(inv) if z[3] == "dead"); o, l = lettered(r, names[j], [n for n in names if n != names[j]])
        yield Cand("eol:%d" % i, "Day of the check: %s\n\nINVENTORY\n%s\n\nSUPPORT ENDS\n%s" % ("%d %s %d" % (day.day, MON[day.month - 1], day.year), "\n".join("%s: %s %s" % (n, z[0], z[1]) for n, z in zip(names, inv)), "\n".join("%s %s: %s" % t for t in tab)), l, o, "eol-%d" % i, "https://endoflife.date/", {"product": inv[j][0], "version": inv[j][1], "support_ended": str(inv[j][2])})

# ------------------------------------------------------------------ configuration and operations
ATTACK = re.compile(r"(?i)attack|crack|exploit|brute|penetrat|pentest|password recover|vulnerab|payload|malware|spoof|phish|wordlist|deauth|sniff|hash(?:es)? (?:recover|crack)|fuzz(?:er|ing)? (?:web|dir)|enumerat")
def plain(c): c = re.sub(r"\{\{\[(-[^|\]]*)\|(-[^\]]*)\]\}\}", r"\2", c); c = re.sub(r"\{\{\[([^|\]]+)\|([^\]]+)\]\}\}", r"\2", c); return re.sub(r"\{\{|\}\}", "", c)
def unmark(t): return re.sub(r"\[(\w{1,3})\]", r"\1", t).replace("`", "'")
def pages():
    P = defaultdict(list)
    for x in rows("select * from {tldr-pages} order by platform,page,i"):
        if x["about"] and not ATTACK.search(x["about"] + " " + x["page"] + " " + x["task"]): P[x["platform"], x["page"]].append({**x, "c": plain(x["command"]), "t": unmark(x["task"])})
    return {k: v for k, v in P.items() if len(v) >= 4 and not any(ATTACK.search(x["task"]) for x in v)}
turl = lambda x: "https://github.com/tldr-pages/tldr/blob/main/pages/%s/%s.md" % (x["platform"], x["page"])
@family("command_for_task", "config-operations", "choice", "publisher_field", "match", "Which command does this?", {}, "The command that the tldr-pages project gives for the task. Wrong options are the other commands on the same page.", ["tldr-pages"], cap=20000, decision="Pick the command to run")
def _():
    for k, v in pages().items():
        for x in v:
            w = [y["c"] for y in v if y["c"] != x["c"] and alike(y["t"], x["t"]) < .9]; r = rng("ct", *k, x["i"]); w = sorted(w, key=lambda c: (-alike(c, x["c"]), c))[:5]
            if len(w) >= 3 and len(x["t"]) >= 12: o, l = lettered(r, x["c"], w); yield Cand("page:" + k[1], "Program: %s. %s\nTask: %s" % (k[1], clean(x["about"], 300), x["t"]), l, o, "%s/%s:%d" % (*k, x["i"]), turl(x), {"page": k[1], "platform": k[0], "command": x["command"]})
@family("command_does_what_is_asked", "config-operations", "noul", "injected_error", "verify", "Does this command do what was asked?", {"yes": "Yes.", "no": "No: it does something else."}, "Pairs of a task and a command from the tldr-pages project. In half of the items code replaces the command by the most similar one from the same page.", ["tldr-pages"], balance=1.0, cap=16000, decision="Approve or stop a command that an agent wants to run")
def _():
    for k, v in pages().items():
        for x in v:
            r = rng("cd", *k, x["i"]); c, e = x["c"], {}; w = sorted((y for y in v if y["c"] != x["c"] and alike(y["t"], x["t"]) < .8), key=lambda y: (-alike(y["c"], x["c"]) - .01 * (y["c"].split()[:2] == x["c"].split()[:2]), y["i"]))
            if not w or len(x["t"]) < 12: continue
            if r.random() < .5: y = r.choice(w[:2]); c = y["c"]; e = {"right_command": x["c"], "command_shown_is_for": y["t"]}
            yield Cand("page:" + k[1], "Program: %s. %s\nAsked: %s\nCommand: %s" % (k[1], clean(x["about"], 300), x["t"], c), "no" if e else "yes", None, "%s/%s:%d" % (*k, x["i"]), turl(x), {"page": k[1], "platform": k[0], **e})

AWSQ = "select distinct on (service,name) * from {aws-api-models} where kind='%s' and length(doc)>=30 order by service,name,version desc"; aurl = lambda x: "https://github.com/boto/botocore/blob/develop/botocore/data/%s/%s/service-2.json" % (x["dir"], x["version"])
def hide(name, doc): return re.sub(r"\b%s\b" % re.escape(name), "this operation", re.sub(r"\s*(?:For more information|See also|To learn more|For an? example)[^.]*\.", "", doc))
@family("api_operation_for_task", "config-operations", "choice", "publisher_field", "match", "Which operation of the service does this?", {}, "The name of the operation in Amazon's own service description. The name is removed from the text. Wrong options are operations of the same service with the closest names.", ["aws-api-models"], cap=16000, decision="Pick the tool or call that does the job")
def _():
    by = defaultdict(list)
    for x in rows(AWSQ % "operation"): by[x["service"]].append(x)
    for sv, X in by.items():
        ns = [x["name"] for x in X]
        for x in X:
            d = clean(hide(x["name"], x["doc"]), 500); r = rng("ao", sv, x["name"]); w = sorted((n for n in ns if n != x["name"]), key=lambda n: (-alike(n, x["name"]), n))[:7]
            if len(w) < 5 or len(d) < 30 or x["name"].lower() in d.lower().replace(" ", ""): continue
            if all(t.lower()[:5] in d.lower() for t in re.findall(r"[A-Z][a-z]+", x["name"])) and r.random() < .7: continue          # the text repeats the name: a part of these is enough
            o, l = lettered(r, x["name"], w[:3] + r.sample(w[3:], min(2, len(w) - 3))); yield Cand("%s:%s" % (sv, x["name"]), "Service: %s\nWhat is needed: %s" % (sv, d), l, o, "%s:%s" % (x["dir"], x["name"]), aurl(x), {"service": sv, "operation": x["name"], "api_version": x["version"]})
CODES = {"400": "400 Bad Request: the request itself is not valid", "403": "403 Forbidden: the caller may not do this", "404": "404 Not Found: the thing asked for does not exist", "409": "409 Conflict: the request clashes with the present state", "429": "429 Too Many Requests: slow down", "500": "500 or 503: the service itself failed or is not available"}
@family("api_error_status", "config-operations", "choice", "publisher_field", "classify", "Which HTTP status does the service return with this error?", CODES, "The status code in Amazon's own service description. The name of the error is withheld, and so are descriptions that give a code.", ["aws-api-models"], balance=3.0, decision="Return the right status, and decide whether to try again")
def _():
    for x in rows(AWSQ % "error"):
        k = {503: "500", 502: "500"}.get(x["status"], str(x["status"])); d = clean(hide(x["name"], x["doc"]), 400)
        if k in CODES and not re.search(r"\b[45]\d\d\b", d) and len(d) >= 30: yield Cand("%s:%s" % (x["service"], x["name"]), "Service: %s\nError: %s%s" % (x["service"], d, "\nFields: " + ", ".join(x["inputs"]) if x["inputs"] else ""), k, None, "%s:%s" % (x["dir"], x["name"]), aurl(x), {"service": x["service"], "error": x["name"], "status": x["status"]})

DOW = "Sunday Monday Tuesday Wednesday Thursday Friday Saturday".split()
def cron_set(f, lo, hi):
    out = set()
    for p in f.split(","):
        p, _, st = p.partition("/"); a, z = (lo, hi) if p == "*" else tuple(map(int, p.split("-"))) if "-" in p else (int(p), hi if st else int(p)); out |= set(range(a, z + 1, int(st or 1)))
    return out
def cron_next(e, t, both=False):
    """The next minute after t that the expression names. When day of month and day of week are both restricted, either is enough (POSIX); `both` asks for both, the usual mistake."""
    m, hr, dm, mo, dw = e.split(); M, H, D, O, W = cron_set(m, 0, 59), cron_set(hr, 0, 23), cron_set(dm, 1, 31), cron_set(mo, 1, 12), {x % 7 for x in cron_set(dw, 0, 7)}; d = t.date()
    for i in range(800):
        day = d + datetime.timedelta(days=i); a, b = day.day in D, day.isoweekday() % 7 in W; ok = (a or b) if dm != "*" and dw != "*" and not both else (a and b)
        if day.month in O and ok:
            for q in sorted(H):
                for n in sorted(M):
                    x = datetime.datetime(day.year, day.month, day.day, q, n)
                    if x > t: return x
@family("cron_next_run", "config-operations", "choice", "arithmetic", "compute", "When does this cron job run next? The fields are minute, hour, day of month, month and day of week (0 is Sunday). If day of month and day of week are both restricted, the job runs when either one matches.", {}, "Computed by code from the expression and the time shown, under the POSIX rule that the question states. Wrong options are the next runs under usual misreadings.", ["instinctbench-programs"], numeric=True, cap=6000, decision="Check a schedule before it goes live")
def _():
    F = lambda x: "%s %d %s %d, %02d:%02d" % (DOW[x.isoweekday() % 7], x.day, MON[x.month - 1], x.year, x.hour, x.minute)
    for i in range(9000):
        r = rng("cron", i); t = datetime.datetime(2026, 1, 1) + datetime.timedelta(minutes=r.randrange(525600)); m = r.choice(["0", "30", "*/15", "5", "15,45", "*/20", "10"]); hr = r.choice([str(r.randint(0, 23)), "*/6", "8-18", "*/4", "0,12", "9-17/2", "*"]); dm = r.choice(["*", "*", "1", "15", "1-7", str(r.randint(2, 28)), "10-20"]); mo = r.choice(["*", "*", "*", "*/3", "1,7", str(r.randint(1, 12))]); dw = r.choice(["*", "1-5", "0", "5", "1", "0,6", "3"]); e = " ".join([m, hr, dm, mo, dw]); right = cron_next(e, t)
        if not right: continue
        Z = [cron_next(e, t, True), cron_next(" ".join([m, hr, dm, mo, str((int(dw) - 1) % 7) if dw.isdigit() else "*"]), t), cron_next(" ".join([m, hr, "*", mo, dw]), t), cron_next(" ".join([m, hr, dm, "*", "*"]), t), cron_next(" ".join([hr if hr.isdigit() else "0", m if m.isdigit() and int(m) < 24 else "0", dm, mo, dw]), t), cron_next(e, right), right + datetime.timedelta(days=1), right - datetime.timedelta(days=1)]
        w = [F(x) for x in dict.fromkeys(z for z in Z if z and z > t and z != right)][:5]
        if len(w) < 3: continue
        o, l = lettered(r, F(right), w); yield Cand("cron:%d" % i, "Now: %s (server time, no change of clocks)\nSchedule: %s" % (F(t), e), l, o, "cron-%d" % i, "https://pubs.opengroup.org/onlinepubs/9799919799/utilities/crontab.html", {"next_run": right.isoformat(sep=" ")})

@family("change_inside_window", "config-operations", "noul", "arithmetic", "compute", "Does the whole change fit inside the maintenance window of the site? Mind the time zones and summer time.", {"yes": "Yes: it starts and ends inside the window.", "no": "No: a part of it falls outside."}, "Computed by code with the IANA time zone database. The windows and the changes are made up.", ["iana-time-zone-database"], numeric=True, balance=1.0, cap=6000, decision="Approve the time of a change")
def _():
    Z = [x["zone"] for x in rows("select zone from {iana-time-zone-database} order by zone")]; Z = [z for z in Z if z.split("/")[0] in ("America", "Europe", "Asia", "Australia", "Africa", "Pacific") and z in zoneinfo.available_timezones()]
    for i in range(16000):
        r = rng("win", i); a, b = r.sample(Z, 2); A, B = zoneinfo.ZoneInfo(a), zoneinfo.ZoneInfo(b); d = datetime.datetime(2026, 1, 1) + datetime.timedelta(days=r.randrange(364)); open_ = d.replace(hour=r.choice([20, 21, 22, 23, 0, 1, 2]), tzinfo=B); ln = r.choice([2, 3, 4, 5]); close = (open_.replace(tzinfo=None) + datetime.timedelta(hours=ln)).replace(tzinfo=B); u = open_.astimezone(datetime.timezone.utc); dur = r.choice([30, 45, 60, 90, 120]); room_ = ln * 60 - dur
        if open_.utcoffset() == A.utcoffset(open_.replace(tzinfo=None)) or close.utcoffset() != open_.utcoffset(): continue
        st = u + datetime.timedelta(minutes=15 * (r.randint(0, room_ // 15) if r.random() < .5 else r.choice([-8, -5, -4, -2, -1, room_ // 15 + 1, room_ // 15 + 2, room_ // 15 + 4, room_ // 15 + 6]))); en = st + datetime.timedelta(minutes=dur); ok = u <= st and en <= close.astimezone(datetime.timezone.utc); s = st.astimezone(A); F = lambda x: "%s %d %s %d, %02d:%02d" % (DOW[x.isoweekday() % 7], x.day, MON[x.month - 1], x.year, x.hour, x.minute)
        if s.utcoffset() != en.astimezone(A).utcoffset(): continue
        yield Cand("win:%d" % i, "Site: %s\nMaintenance window, local time at the site: %s, for %d hours\n\nRequested by a team in: %s\nStart of the change, local time of the team: %s\nLength of the change: %d minutes" % (b, F(open_), ln, a, F(s), dur), "yes" if ok else "no", None, "win-%d" % i, "https://www.iana.org/time-zones", {"window_utc": "%s to %s" % (u.strftime("%F %H:%M"), close.astimezone(datetime.timezone.utc).strftime("%F %H:%M")), "change_utc": "%s to %s" % (st.strftime("%F %H:%M"), en.strftime("%F %H:%M"))})

@family("firewall_lets_through", "config-operations", "noul", "arithmetic", "compute", "Is this connection allowed? The rules are read from the top, the first one that matches decides, and what matches no rule is denied.", {"yes": "Yes: it is allowed.", "no": "No: it is denied."}, "Computed by code from the rules shown. Names and ports of the services are those in the IANA registry; the rules and addresses are made up.", ["iana-port-registry"], numeric=True, balance=1.0, cap=6000, decision="Find out why a connection fails")
def _():
    S = [x for x in rows("select service,min(port) port,min(about) about from {iana-port-registry} where protocol='tcp' and service in ('ssh','smtp','domain','http','https','ldap','ldaps','imaps','ms-sql-s','mysql','postgresql','redis','amqp','mqtt','ntp','snmp','kerberos','nfs','submission','http-alt','xmpp-client','git','rsync','ftp','telnet','sip','radius','syslog-tls','domain-s','couchdb','cassandra','zookeeper','mongodb','docker-s','etcd-client','memcache','ipp','epmd','nats','cql') group by 1 order by 1")]
    for i in range(14000):
        r = rng("fw", i); base = r.choice(["10.%d" % r.randint(0, 200), "172.%d" % r.randint(16, 31), "192.168"]); x = r.randint(0, 240); ip = "%s.%d.%d" % (base, x, r.randint(1, 254)); tgt = r.choice(S); R = []
        def net():
            k = r.randrange(6); bits = r.choice([20, 21, 22, 23, 25, 26, 27])
            if k == 0: return "0.0.0.0/0"
            if k == 1: return base + (".0.0/16")
            a = ip if k < 5 else "%s.%d.%d" % (base, min(255, x + r.choice([1, 2, 4])), r.randint(1, 254)); n = ipaddress.ip_network("%s/%d" % (a, bits), strict=False); return str(n) if r.random() < .6 else str(ipaddress.ip_network((int(n.network_address) ^ (1 << (32 - bits)), bits)))
        for _ in range(r.randint(4, 7)):
            s = tgt if r.random() < .6 else r.choice(S); lo = s["port"]; port = str(lo) if r.random() < .7 else "%d-%d" % (max(1, lo - r.randint(0, 40)), lo + r.randint(0, 60)) if r.random() < .6 else "any"; R.append((r.choice(["allow", "deny"]), net(), port))
        def hit(q): return ipaddress.ip_address(ip) in ipaddress.ip_network(q[1]) and (q[2] == "any" or int(q[2].split("-")[0]) <= tgt["port"] <= int(q[2].split("-")[-1]))
        j = next((n for n, q in enumerate(R) if hit(q)), None); ok = j is not None and R[j][0] == "allow"
        if j == 0 and r.random() < .6 or j is None and r.random() < .5: continue
        yield Cand("fw:%d" % i, "RULES (action, source, destination port, all TCP)\n%s\n\nCONNECTION\nFrom %s to the %s service on port %d" % ("\n".join("%d. %s %s port %s" % (n, *q) for n, q in enumerate(R, 1)), ip, tgt["service"], tgt["port"]), "yes" if ok else "no", None, "fw-%d" % i, "https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml", {"deciding_rule": j + 1 if j is not None else "none"})

def owner_re(p):
    """A CODEOWNERS pattern as a regular expression (the rules of .gitignore, without negation)."""
    q = p.strip("/"); top = p.startswith("/") or "/" in q; e = glob_re(q).pattern[:-2]; return re.compile(("" if top else "(?:.*/)?") + e + (r"/.*" if p.endswith("/") else r"(?:/.*)?" if not q.split("/")[-1].startswith("*") or q.endswith("**") else "") + r"\Z")
@family("team_that_must_review", "code-review", "choice", "arithmetic", "compute", "Which team has to review a change to this file? Rules are read from the top and the last one that matches decides. A pattern that starts with a slash counts from the top folder, one that ends with a slash covers everything below that folder.", {}, "Computed by code from the rules shown. Rules and file names are those of the project's own CODEOWNERS file; each item shows a part of the rules, in their order. Rules that name persons are left out.", ["code-owner-files"], cap=8000, decision="Ask the right people for a review")
def _():
    for x in rows("select * from {code-owner-files}"):
        R = [(p, o, owner_re(p)) for p, o in json.loads(x["rules"]) if len(o) == 1]; used = Counter(); n = 0
        for f in x["files"]:
            m = [i for i, q in enumerate(R) if q[2].match(f)]
            if not m or n >= 900: continue
            r = rng("co", x["repo"], f); keep = set(m if len(m) < 4 else r.sample(m, 3)); d = f.split("/"); near = sorted((i for i in range(len(R)) if i not in m), key=lambda i: (-len(os.path.commonprefix([d, R[i][0].strip("/").split("/")])), h(R[i][0], f)))[:14]; keep |= set(r.sample(near, min(len(near), 9 - len(keep)))); K = [R[i] for i in sorted(keep)]; win = [q for q in K if q[2].match(f)][-1]; right = win[1][0]; w = list(dict.fromkeys(q[1][0] for q in K if q[1][0] != right))
            if len(w) < 3 or used[win[0]] >= 14: continue
            used[win[0]] += 1; n += 1; o, l = lettered(r, right, r.sample(w, min(5, len(w)))); yield Cand("%s:%s" % (x["repo"], "/".join(d[:3])), "CODEOWNERS (part)\n%s\n\nFILE CHANGED\n%s" % ("\n".join("%s %s" % (q[0], q[1][0]) for q in K), f), l, o, "%s:%s" % (x["repo"], f), "https://github.com/%s/blob/HEAD/%s" % (x["repo"], x["path"]), {"project": x["repo"], "licence": x["licence"], "deciding_pattern": win[0], "patterns_that_match": [q[0] for q in K if q[2].match(f)]})

TYPO = re.compile(r"(?i)\btypos?\b|misspell|\bspelling\b")
@functools.lru_cache(1)
def word_use():
    """In how many projects each word stands in a line that a commit kept or added."""
    P = defaultdict(set)
    for x in many(DIFF):
        for _, _, L in hunks(x["patch"]):
            for l in L:
                if l[:1] in " +": [P[w.lower().strip("'")].add(x["repo"]) for w in re.findall(r"[A-Za-z']+", l[1:])]
    return {w: len(r) for w, r in P.items()}
def misspelt(a, b):
    """True when a is no word that three projects use, b is one, neither is a name in code, and at most two letters differ. "will" for "would" is a choice of words, not a typing error."""
    k = lambda w: word_use().get(w.lower().strip("'"), 0); p = list(range(len(b) + 1))
    for i, c in enumerate(a.lower(), 1):
        n = [i]; [n.append(min(p[j] + 1, n[-1] + 1, p[j - 1] + (c != d))) for j, d in enumerate(b.lower(), 1)]; p = n
    return p[-1] <= 2 and k(a) < 3 <= k(b) and not re.search(r"[a-z][A-Z]", a + " " + b)
@family("real_typo_in_text", "code-review", "noul", "later_record", "read", "Does this passage contain a spelling or typing error?", {"yes": "Yes: there is at least one.", "no": "No: it is clean."}, "Lines of comments, messages and documentation exactly as the project published them, before or after a commit that its author calls a typo fix. Code keeps only fixes of a word that fewer than three of the projects use into one that three or more use, with at most two letters different, so that a change of wording does not count as an error. The errors stood in the published text. The version after the fix could still hold another error that nobody noticed.", DIFF, balance=1.0, real=True, cap=3000, decision="Proofread documentation and messages")
def _():
    for x in many(DIFF):
        if not TYPO.search(x["subject"]): continue
        for n, (p, _, L) in enumerate(hunks(x["patch"])):
            m = [l[1:] for l in L if l[0] == "-"]; a = [l[1:] for l in L if l[0] == "+"]
            if len(m) != 1 or len(a) != 1: continue
            u, v = re.findall(r"[A-Za-z']+", m[0]), re.findall(r"[A-Za-z']+", a[0]); diff = [(s, t) for s, t in itertools.zip_longest(u, v, fillvalue="") if s != t]
            if len(diff) != 1 or len(u) < 6 or not all(diff[0]) or diff[0][0].lower() == diff[0][1].lower() or min(map(len, diff[0])) < 3 or not 0 < sum(1 for _ in itertools.takewhile(lambda z: z[0] == z[1], zip(*diff[0]))) or re.search(r"[=(){};]\s*$", m[0]) or not misspelt(*diff[0]) or re.search(r"\b(?:english|french|german|spanish|italian|russian|chinese|japanese|korean|european|american|monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|april|june|july|august|september|october|november|december)\b", a[0]): continue      # a small letter there is a slip of its own
            y = rng("ty", x["sha"], n).random() < .5; i = next(j for j, l in enumerate(L) if l[0] == "-"); K = [l for l in L[max(0, i - 2):i + 4] if l[0] != ("+" if y else "-")]
            yield Cand("%s:%s" % (x["repo"], x["sha"]), "Project: %s\nFile: %s\n\n%s" % (pname(x["repo"]), p, textwrap.dedent("\n".join(l[1:] for l in K))), "yes" if y else "no", None, "%s:%d" % (x["sha"], n), commit_url(x["repo"], x["sha"]), proof(x, shown="before" if y else "after", published=diff[0][0], corrected=diff[0][1]), x["repo"] + "@" + x["sha"], day(x)); break
