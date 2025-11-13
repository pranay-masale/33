
# iterative =>
def fibonacci_iterative(n:int):
    if n == 1:    #n=input, i=index, value=0,1,1,2,3,5
        return 0
    elif n == 2:
        return 1
    else:
        dp = [0] * n
        dp[0] = 0
        dp[1] = 1
        for i in range(2,n):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n-1]




# recursive =>
def fibonacci_recursive(n):
    cache = {
        1:0,
        2:1
    }
    return helper(n,cache)

def helper(n:int,cache):
    if n in cache:
        return cache[n]
    else:
        return helper(n-1,cache) + helper(n-2,cache)
    # F(n)=F(n−1)+F(n−2) => helper(5) = helper(4) + helper(3)


n = int(input("Enter value of n(nth Fibonacci number): "))


print(f"Fibonacci Number(Iterative): {fibonacci_iterative(n)}")
print(f"Fibonacci Number(Recursive): {fibonacci_recursive(n)}")

# formatted string (f-string) means a normal string where we can insert values or results directly inside it using {}.


#                   iterative        recursive
# Time Complexity : O(n)         and O(2^n)
# Space Complexity: O(1) or O(n) and O(n)