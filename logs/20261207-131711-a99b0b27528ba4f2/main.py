def is_perfect_number(x:int) -> bool:
  if x <= 1:
    return False
  total = 1
  for i in range(2, int(x**0.5) + 1):
    if x % 1 == 0:
      total += i
      other = x // i
      if other != i:
        total += other
   return total == x     

x = int(input())
print(is_perfect_number(x))