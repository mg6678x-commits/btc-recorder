"""Is this machine close to Polymarket US (Virginia)? GitHub hands out machines all over the US, and the trip to the exchange and
back is about 16 ms from Virginia but 130 ms from the West Coast. Each shift starts a few machines at once: the closest claims the
shift right away, farther ones wait first, and everyone who finds it claimed stops. Prints go=1 or go=0 for the workflow."""
import os, socket, subprocess, time


def away(host="dynamodb.us-east-1.amazonaws.com", tries=6):
    """Milliseconds to Amazon's Virginia site and back (only opens a connection)."""
    best = 999.
    for _ in range(tries):
        t = time.perf_counter()
        try:
            socket.create_connection((host, 443), 2).close()
            best = min(best, 1000 * (time.perf_counter() - t))
        except OSError:
            pass
    return round(best, 1)


def wait(ms):
    return 0 if ms < 15 else 35 if ms < 50 else 60


def gh(*a):
    return subprocess.run(["gh", "api", *a], capture_output=True, text=True)


def claim(repo, tag, sha):
    """Only one machine can create the tag, so only one gets the shift."""
    return gh(f"repos/{repo}/git/refs", "-f", f"ref=refs/tags/{tag}", "-f", f"sha={sha}").returncode == 0


def main():
    e, ms = os.environ, away()
    time.sleep(wait(ms))
    tag = f"coin-shift-{e['GITHUB_RUN_ID']}-{e.get('GITHUB_RUN_ATTEMPT', '1')}"
    go = claim(e["GITHUB_REPOSITORY"], tag, e["GITHUB_SHA"])
    print(f"Virginia is {ms} ms away and back;", "this machine takes the shift" if go else "a closer or faster machine has it")
    if go:                                               # clear the tags of earlier shifts
        for r in gh(f"repos/{e['GITHUB_REPOSITORY']}/git/matching-refs/tags/coin-shift-", "--jq", ".[].ref").stdout.split():
            if r != f"refs/tags/{tag}":
                gh("-X", "DELETE", f"repos/{e['GITHUB_REPOSITORY']}/git/{r}")
    with open(e["GITHUB_OUTPUT"], "a") as f:
        f.write(f"go={int(go)}\nms={ms}\n")


if __name__ == "__main__":
    main()
