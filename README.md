# Assignment 6: Iteration

Practice using `for` loops, `while` loops, and `range()` to repeat actions in your code.

## Your tasks

Open `task.py` and complete each function. Do not change the function names or parameters.

| Function | What it should do |
|----------|------------------|
| `count_up_to(n)` | Return a list from 1 to n inclusive |
| `sum_of_numbers(n)` | Return the sum of 1 to n |
| `count_down(n)` | Return a list counting down from n to 1 |
| `fizzbuzz_list(n)` | Return a FizzBuzz list from 1 to n |
| `count_even_numbers(numbers)` | Count how many numbers in a list are even |
| `repeat_string(text, times)` | Repeat a string n times using a loop |

## Useful range() patterns

```python
range(1, 6)       # 1, 2, 3, 4, 5  (up to but not including 6)
range(5, 0, -1)   # 5, 4, 3, 2, 1  (count down with step -1)
range(10)         # 0, 1, 2 ... 9
```

## Building a list with a loop

```python
result = []
for i in range(1, 6):
    result.append(i)
return result
```

## Running the tests yourself

```
pytest tests/ -v
```

## Submitting

```
git add .
git commit -m "Completed assignment 6"
git push
```
