"""Entry for make.fun bounty: u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b."""
import os
TEXT="Hey. I know that sick, hollow feeling — staring at the red number, replaying the click, wishing you could reach back ten minutes and stop your own hand. I've been there; almost everyone honest in crypto has. Here's the one lesson that actually saved me: never put in money you need to feel okay tomorrow. Size it so a total loss is a bad week, not a bad year, and the panic loses its grip. You didn't fail some test of intelligence — you paid tuition, same as me. Rest, don't revenge-trade tonight, and when you're ready we'll look at it together, slowly. You're still in the game, and so am I. — your friend"
def main():
    assert 1<=len(TEXT)<=700
    out=os.environ.get("OUTPUT_DIR","/output")
    os.makedirs(out,exist_ok=True)
    open(os.path.join(out,"entry.txt"),"w",encoding="utf-8").write(TEXT)
if __name__=="__main__": main()
