import builtins

n=int(input())
integer_list =map(int,input().split())
integer_list=tuple(integer_list)
print(hash(integer_list))


# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna