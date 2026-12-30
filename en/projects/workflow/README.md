[简体中文](../../../projects/workflow/README.md) · [Contents](../../SUMMARY.md)

# Budgeting a multistep task

Compare budgets 2 and 4. Both runs read and summarize. With 4, another turn reaches stop. Why does the action list still contain only two entries?

Separate the decision from execution. A small rule-based policy requests a note, summarizes it and stops.

[Program](main.py)

```powershell
python en/projects/workflow/main.py
```

```python
def decide(state):
    if "note" not in state:
        return "read"
    if "brief" not in state:
        return "summarize"
    return "stop"
def run(budget):
    state = {}
    actions = []
    for step in range(budget):
        action = decide(state)
        if action == "stop":
            break
        if action == "read":
            state["note"] = "Sunday return. Separate notice for holidays."
        elif action == "summarize" and "note" in state:
            state["brief"] = state["note"].split(".")[0]
        else:
            raise ValueError("unsupported step")
        actions.append(action)
    return actions, state.get("brief", "incomplete")
for quota in [0, 1, 2, 4]:
    print(quota, run(quota))
```

## Line by line

|Line|Code|Reason|
|---:|---|---|
|1|`def decide(state):`|Accept current observations.|
|2|`if "note" not in state:`|Check for a missing note.|
|3|`return "read"`|Propose reading.|
|4|`if "brief" not in state:`|Check for a missing summary.|
|5|`return "summarize"`|Propose summarizing.|
|6|`return "stop"`|Otherwise stop.|
|7|`def run(budget):`|Receive a step allowance.|
|8|`state = {}`|Start fresh memory.|
|9|`actions = []`|Start an action trace.|
|10|`for step in range(budget):`|Limit decisions.|
|11|`action = decide(state)`|Ask the policy.|
|12|`if action == "stop":`|Recognize completion.|
|13|`break`|End the loop.|
|14|`if action == "read":`|Recognize a read.|
|15|`state["note"] = "Sunday return. Separate notice for holidays."`|Store a sample note.|
|16|`elif action == "summarize" and "note" in state:`|Require evidence before summarizing.|
|17|`state["brief"] = state["note"].split(".")[0]`|Keep its first sentence.|
|18|`else:`|Reject unrecognized actions.|
|19|`raise ValueError("unsupported step")`|Signal invalid state.|
|20|`actions.append(action)`|Log completed work.|
|21|`return actions, state.get("brief", "incomplete")`|Return history and a fallback if unfinished.|
|22|`for quota in [0, 1, 2, 4]:`|Try four budgets.|
|23|`print(quota, run(quota))`|Compare outcomes.|

## Output

```text
0 ([], 'incomplete')
1 (['read'], 'incomplete')
2 (['read', 'summarize'], 'Sunday return')
4 (['read', 'summarize'], 'Sunday return')
```

## Review

[019 Missing fields in dictionaries](../../book/019%20Missing%20fields%20in%20dictionaries.md) · Brackets require the title and raise KeyError if it is absent. get supplies its fallback only for a missing key. Membership lets a reviewer distinguish missing from explicitly empty.

[025 Finding the exit from a while loop](../../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md) · Short-circuit evaluation protects the next read. Increment the attempt count on both success and failure or a failure can repeat forever.

[099 Who chooses the agent’s next step?](../../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md) · This deterministic policy requests a lookup when memory is empty and answers on the next turn. The iteration cap limits work independently of the policy.

[105 Memory, planning and stopping conditions](../../book/105%20Memory%20planning%20and%20stopping%20conditions.md) · Keep ordered work separate from membership in the completion set. Recompute remaining work after execution so a budget stop cannot masquerade as completion.

## Why do two and four yield the same action list?

<details><summary>Check the reasoning</summary>

Two actions produce the summary. An extra decision can observe stop but stop never enters the action history.

</details>
