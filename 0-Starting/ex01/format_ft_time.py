import time

now = time.time()
date = time.strftime("%b %d %Y")

print(f"Seconds since January 1, 1970: {now:,.4f} or {now:.2e} in scientific notation")
print(date)
