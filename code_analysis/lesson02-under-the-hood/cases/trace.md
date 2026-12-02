# Tracing a value (P4)

Follow one value through the code, by hand. Write one row per line where the value is **used, copied or changed**.

**Example** (from T4):
```python
def welcome(user):
    name = user.name.strip()      # line 2
    message = "Hi " + name        # line 3
    print(message)                # line 4
```
| Step | Line | What happens to the value | Now called |
|---|---|---|---|
| 1 | 2 | `user.name` enters the function, spaces removed | `name` |
| 2 | 3 | combined with "Hi " | `message` |
| 3 | 4 | **leaves** the program: printed on the screen | — |

---

## Trace 1 — `S16`, the value `term`
Start: `term` is the text a user typed into the search box. Follow it until it leaves `by_title()`.

| Step | Line | What happens to the value | Now called |
|---|---|---|---|
| 1 |  |  |  |

Where does it end up? What could a user change there by typing something unusual?

## Trace 2 — `S20`, the value `member.email`
Start: `member.email` arrives in `register()`. Follow it.

| Step | Line | What happens to the value | Now called |
|---|---|---|---|
| 1 |  |  |  |

Where does it end up? Who could see it there?
