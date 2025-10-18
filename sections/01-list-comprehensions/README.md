# 01 — List Comprehensions

This section focuses on mastering Python list comprehensions.

## Level 1 — Basic Transformations

Implement list comprehensions to achieve the following:

1. Create a list of squares for numbers 1–10 → `[1, 4, 9, 16, …]`.
2. Create a list of strings "A1", "A2", "A3", … "A5".
3. Create a list of even numbers between 0–20.
4. Convert a list of temperatures in Celsius to Fahrenheit using `F = (C * 9/5) + 32`, given `celsius = [0, 10, 20, 30]`.

## Level 2 — With Conditions

1. From `nums = [1,2,3,4,5,6,7,8,9]`, get only numbers divisible by 3.
2. From `words = ["apple","banana","cherry","kiwi"]`, get only words with more than 5 letters.
3. Create a list of squares for even numbers from 0–10.
4. From `names = ["Amy","Ben","Christopher","Dee"]`, include names starting with "C" or "D".

## Level 3 — Nested or Paired Loops

1. Combine two lists:
   ```python
   colors = ["red", "blue"]
   things = ["car", "shirt"]
   ```
   → `["red car","red shirt","blue car","blue shirt"]`
2. Make a deck of cards for suits and ranks:
   ```python
   suits = ["hearts","clubs","diamonds","spades"]
   ranks = [str(n) for n in range(2,11)] + ["J","Q","K","A"]
   ```
   → `["2 hearts", "3 hearts", …, "A spades"]`
3. Flatten a 2D list:
   ```python
   matrix = [[1,2,3],[4,5,6],[7,8,9]]
   ```
   → `[1,2,3,4,5,6,7,8,9]`

## Level 4 — Comprehension with Inline Logic

1. Replace even numbers with "even" and odd with "odd" for `range(5)`.
2. Given `names = ["bob","AMY","John"]`, make a list of them all lowercase.
3. Given `words = ["apple","pear","peach"]`, return the first letter of each word.
4. Given `nums = [10, -3, 0, 5, -9]`, create a list of "positive", "negative" or "zero" strings.

---

### How to Use

Open `src/exercises.py` and fill in the functions with list comprehensions only. Run `pytest -q` to check your work.