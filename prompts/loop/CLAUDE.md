# Improvement loop

Pattern from Karpathy's [autoresearch](https://github.com/karpathy/autoresearch): try a change, measure it, keep it only if the number is better.

Use it when one command gives one trusted number (speed, size, failed tests, tokens). A loop can use many tokens. Start it only when the user asks.

## Agree first

- The number, and the command that prints it.
- The files you may change. The measuring code is not one of them.
- The limits: most attempts, most time per attempt. Stop when you reach one.

## Loop

1. Work on a new git branch with no uncommitted work.
2. Make one small change.
3. Run the command. Send the output to a file. Read only the number.
4. Better: commit. Not better: undo only your own change.
5. Add one line to a results file: attempt, number, kept or not.

Prefer less code when results are equal. The original tells the agent to run without stopping; here the limits apply.
