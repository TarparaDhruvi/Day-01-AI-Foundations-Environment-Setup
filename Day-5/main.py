# Basic while
count = 0
while count < 5:
    print(count)
    count += 1     # ← ALWAYS update the condition variable!

# User input loop
while True:
    answer = input("Type 'quit' to exit: ")
    if answer.lower() == "quit":
        break
    print(f"You typed: {answer}")

# # Countdown
# n = 10
# while n > 0:
#     print(n, end=" ")
#     n -= 1
# print("Go!")

# # while with else (runs when condition becomes False, not on break)
# attempts = 3
# while attempts > 0:
#     pwd = input("Password: ")
#     if pwd == "secret":
#         print("Access granted")
#         break
#     attempts -= 1
# else:
#     print("Account locked — too many attempts")