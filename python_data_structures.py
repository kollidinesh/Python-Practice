import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

# ---------------------------------------------------------------------------
# 1. Indexing (List, Tuple, String)
# ---------------------------------------------------------------------------
numbers_list = [10, 20, 30, 40]
numbers_tuple = (10, 20, 30, 40)
str1 = "India is a beautiful country to live"

try:
    logging.info("3rd item (+ve): %s", numbers_list[2])
    logging.info("3rd item (-ve): %s", numbers_list[-2])
    logging.info("Tuple item 1: %s", numbers_tuple[1])
    logging.info("String char 0: %s", str1[0])
    logging.info("Bad index: %s", numbers_list[10])
except IndexError as e:
    logging.error("Index out of range: %s", e)

# ---------------------------------------------------------------------------
# 2. Single & Double Slicing
# ---------------------------------------------------------------------------
try:
    logging.info("List [1:]: %s", numbers_list[1:])
    logging.info("List [:2]: %s", numbers_list[:2])
    logging.info("List [::2]: %s", numbers_list[::2])
    logging.info("Tuple [::3]: %s", numbers_tuple[::3])
    logging.info("String [::3]: %s", str1[::3])
except (IndexError, TypeError) as e:
    logging.error("Slicing failed: %s", e)

# ---------------------------------------------------------------------------
# 3. Mutability: List (changeable) vs Tuple (immutable)
# ---------------------------------------------------------------------------
try:
    numbers_list[2] = 60
    logging.info("Updated list: %s", numbers_list)
except TypeError as e:
    logging.error("List update failed: %s", e)

try:
    numbers_tuple[2] = 60  # Raises TypeError
except TypeError as e:
    logging.warning("Cannot modify tuple: %s", e)

# ---------------------------------------------------------------------------
# 4. Sets (deduplicate & add, no indexing)
# ---------------------------------------------------------------------------
raw_numbers = [1, 1, 2, 2, 1, 1, 1, 2, 3]
number_set = set(raw_numbers)
logging.info("Deduped set: %s", number_set)

try:
    number_set.add(4)
    logging.info("Set after add: %s", number_set)
    logging.info("Set indexing: %s", number_set[0])  # Raises TypeError
except TypeError as e:
    logging.warning("Sets do not support indexing: %s", e)

# ---------------------------------------------------------------------------
# 5. Dictionaries (key lookup & missing keys)
# ---------------------------------------------------------------------------
profile_info = {"name": "Kumar", "gender": "Male", "city": "Bangalore"}

try:
    logging.info("City: %s", profile_info["city"])
    logging.info("Missing key: %s", profile_info["city1"])
except KeyError as e:
    logging.error("Key not found in dict: %s", e)

try:
    logging.info("Unquoted key: %s", profile_info[city])  # NameError
except NameError as e:
    logging.error("Variable name missing (did you mean quotes?): %s", e)

# ---------------------------------------------------------------------------
# 6. Nested Dictionaries & List of Dictionaries
# ---------------------------------------------------------------------------
profile_dict = {
    "name": "Kumar Makala",
    "location": {  # Fixed typo from 'localtion'
        "country": "India",
        "state": "AP",
        "city": "Tirupati",
        "pin": 517167,
    },
    "gender": "Male",
    "phone": "+91 9848000029",
}

try:
    logging.info("Phone: %s", profile_dict["phone"])
    logging.info("Nested city: %s", profile_dict["location"]["city"])
except KeyError as e:
    logging.error("Nested dict lookup failed: %s", e)

users = [
    {"name": "Kumar", "city": "Bangalore"},
    {"name": "Rahul", "city": "Delhi"},
]

try:
    logging.info("Rahul's city: %s", users[1]["city"])
    logging.info("Out-of-range user: %s", users[5]["city"])
except (IndexError, KeyError) as e:
    logging.error("List-of-dicts lookup failed: %s", e)
