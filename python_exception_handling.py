# 1. ZeroDivisionError - dividing by zero
a = 10
b = 0
try:
    result = a / b
except ZeroDivisionError:
    print("You cannot divide by zero")
else:
    print("Result:", result)
finally:
    print("Division process completed\n")


# 2. ValueError - right type, but wrong value
text = "abc"
try:
    number = int(text)
except ValueError:
    print(text, "is not a number")
else:
    print("Converted number:", number)
finally:
    print("Number conversion completed\n")


# 3. TypeError - mixing types that don't work together
label = "Age: "
age = 25
try:
    message = label + age
except TypeError:
    print("Cannot add text and number")
else:
    print(message)
finally:
    print("Text joining completed\n")


# 4. IndexError - list position does not exist
fruits = ["apple", "banana"]
position = 5
try:
    item = fruits[position]
except IndexError:
    print("No item at position", position)
else:
    print("Item found:", item)
finally:
    print("List search completed\n")


# 5. KeyError - dictionary key does not exist
user = {"name": "Dinesh", "city": "Chennai"}
key = "email"
try:
    value = user[key]
except KeyError:
    print("No", key, "key in the dictionary")
else:
    print("Value found:", value)
finally:
    print("Dictionary lookup completed\n")


# 6. AttributeError - using a method that does not exist
word = "hello"
try:
    word.push("!")
except AttributeError:
    print("Strings do not have push()")
else:
    print("Method worked")
finally:
    print("Method call completed\n")


# 7. NameError - using a variable that was never created
marks = 90
try:
    print(score)          # 'score' was never created, only 'marks'
except NameError:
    print("Variable 'score' is not defined")
else:
    print("Variable found")
finally:
    print("Variable check completed\n")


# 8. FileNotFoundError - opening a file that is not there
file_name = "missing.txt"
try:
    file = open(file_name)
except FileNotFoundError:
    print(file_name, "not found")
else:
    print("File opened")
    file.close()
finally:
    print("File operation completed\n")


# 9. ModuleNotFoundError - importing a library that is not installed
try:
    import fake_library
except ModuleNotFoundError:
    print("Library not installed")
else:
    print("Library imported")
finally:
    print("Library import check completed\n")


# 10. Print the actual error message using "as e"
total = 100
count = 0
try:
    average = total / count
except ZeroDivisionError as e:
    print("Error message:", e)
else:
    print("Average:", average)
finally:
    print("Average calculation completed\n")


# 11. Many except blocks - each one handles a different error
amount = 100
text = "10"
try:
    number = int(text)
    result = amount / number
except ValueError:
    print("Not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result:", result)
finally:
    print("Calculation completed\n")


# 12. One except for many errors - use brackets
numbers = [1, 2, 3]
index = 10
try:
    value = numbers[index]
except (IndexError, KeyError):
    print("Index or key problem")
else:
    print("Value found:", value)
finally:
    print("List lookup completed\n")


# 13. No error happens - so else runs, except is skipped
a = 10
b = 2
try:
    result = a / b
except ZeroDivisionError:
    print("Error")
else:
    print("No error, result =", result)
finally:
    print("Division process completed\n")


# 14. finally runs even when there is an error
price = 500
quantity = 0
try:
    price_per_item = price / quantity
except ZeroDivisionError:
    print("Error happened")
else:
    print("Price per item:", price_per_item)
finally:
    print("Price calculation completed\n")


# 15. Catch any error using Exception
text = "xyz"
try:
    number = int(text)
except Exception as e:
    print("Something went wrong:", e)
else:
    print("Number:", number)
finally:
    print("Conversion completed\n")


# 16. raise - create an error yourself
age = -5
try:
    if age < 0:
        raise ValueError("Age cannot be negative")
except ValueError as e:
    print(e)
else:
    print("Age is valid:", age)
finally:
    print("Age validation completed\n")


# 17. Custom exception - your own error type
class LowBalanceError(Exception):
    pass

balance = 500
min_balance = 1000
try:
    if balance < min_balance:
        raise LowBalanceError("Balance is too low")
except LowBalanceError as e:
    print(e)
else:
    print("Balance is fine:", balance)
finally:
    print("Balance check completed\n")


# 18. AssertionError - assert checks a condition
marks = 120
max_marks = 100
try:
    assert marks <= max_marks, "Marks cannot be more than 100"
except AssertionError as e:
    print(e)
else:
    print("Marks are valid:", marks)
finally:
    print("Marks validation completed\n")


# 19. Exception handling inside a function
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
    else:
        print("Result:", result)
    finally:
        print("Division attempt done")

safe_divide(10, 2)
safe_divide(10, 0)
print("All divisions completed\n")


# 20. Exception in a loop - skip the bad values, keep going
values = ["10", "abc", "30"]
for v in values:
    try:
        number = int(v)
    except ValueError:
        print(v, "is not a number, skipped")
    else:
        print(v, "doubled is", number * 2)
    finally:
        print("Checked", v)
print("All values processed")
