def index_of_k(arr, k) -> int:
    for i, val in enumerate(arr, start=1):
      if val == k:
        return i
      return -1  

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))