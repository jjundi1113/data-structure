# 202630126 이준서

## 11월 26일 - 재귀 함수(Recursive Function)

### 1. 재귀 함수의 기본 개념

재귀 함수는 함수가 실행되는 도중에 자기 자신을
다시 호출하는 함수이다.

큰 문제를 작은 문제로 나누어 해결할 수 있으며,
반복문과 비슷한 기능을 구현할 수 있다.

| 구성 요소 | 역할 |
| --- | --- |
| 종료 조건 | 함수의 반복 호출을 멈추는 조건 |
| 재귀 호출 | 함수 내부에서 자기 자신을 호출 |
| return | 함수의 실행을 종료하고 결과를 반환 |
| 호출 스택 | 호출된 함수의 실행 정보를 저장 |

종료 조건이 없거나 종료 조건에 도달하지 못하면
재귀 호출이 계속되어 오류가 발생할 수 있다.

### 2. 재귀 함수의 실행 순서

```python
def callback(num):
    num -= 1

    if num == 0:
        print("Count reached zero. Stopping execution.")
        return

    print("Callback function executed. count", num)
    callback(num)
    print("Callback function executed. count", num)

callback(3)
```

실행 결과

```
Callback function executed. count 2
Callback function executed. count 1
Count reached zero. Stopping execution.
Callback function executed. count 1
Callback function executed. count 2
```

num의 값을 하나씩 감소시키면서 함수를 다시 호출한다.

종료 조건에 도달하면 마지막에 호출된 함수부터
순서대로 돌아오면서 남아 있는 출력문을 실행한다.

### 3. 재귀 함수를 이용한 숫자의 합

```python
def add_numbers(start, end):
    if end <= start:
        return start

    return end + add_numbers(start, end - 1)

print(add_numbers(1, 10))
```

실행 결과

```
55
```

end의 값을 하나씩 감소시키고,
각 함수에서 반환되는 값을 더하여 합계를 계산한다.

등차수열의 합 공식을 이용하면 재귀 호출 없이도
합계를 계산할 수 있다.

```python
def add_numbers(start, end):
    foo = ((start + end) * (end - start + 1)) / 2
    print("woo:", foo)

add_numbers(1, 100000)
```

실행 결과

```
woo: 5000050000.0
```

### 4. 팩토리얼 계산

팩토리얼은 1부터 주어진 자연수까지의 모든 수를
곱하는 연산이다.

```
5! = 5 × 4 × 3 × 2 × 1 = 120
```

```python
def factorial(n):
    if n == 1:
        print("n:", n)
        return 1

    print("n:", n)
    foo = factorial(n - 1)
    print("n:", n)

    return n * foo

print(factorial(5))
```

실행 결과

```
n: 5
n: 4
n: 3
n: 2
n: 1
n: 2
n: 3
n: 4
n: 5
120
```

n이 1이 될 때까지 재귀 호출을 진행하고,
함수가 반환될 때 각각의 숫자를 곱한다.

### 5. 카운트다운 구현

재귀 함수와 반복문을 사용하여 같은 결과를
출력할 수 있다.

#### 재귀 함수 사용

```python
def countdown(n):
    if n == 0:
        print("발사!!!")
        return

    print(n)
    countdown(n - 1)

countdown(5)
```

#### 반복문 사용

```python
def countdown(n):
    for i in range(n, 0, -1):
        print(i)

    print("발사!!!")

countdown(5)
```

두 방식의 실행 결과

```
5
4
3
2
1
발사!!!
```

재귀 함수는 자기 자신을 호출하여 숫자를 감소시키고,
반복문은 range()를 사용하여 숫자를 감소시킨다.

### 6. 재귀 함수를 이용한 별 출력

```python
def print_starts(n):
    if n == 0:
        return

    print_starts(n - 1)
    print("*" * n)

print_starts(5)
```

실행 결과

```
*
**
***
****
*****
```

출력문보다 재귀 호출을 먼저 실행하기 때문에
함수가 반환되는 과정에서 별이 출력된다.

따라서 별의 개수가 1개부터 5개까지 증가한다.

### 7. 이중 반복문을 이용한 구구단

```python
def multiplication_table():
    for i in range(1, 10):
        for j in range(1, 10):
            print(f"{i} * {j} = {i * j:2}")
        print()

multiplication_table()
```

- i : 구구단의 단을 결정하는 변수
- j : 각 단에서 곱하는 숫자
- i * j : 두 숫자의 곱셈 결과
- :2 : 출력 결과를 최소 두 칸 너비로 표시

반복문 내부에 또 다른 반복문을 작성하여
1단부터 9단까지 출력할 수 있다.

### 8. 거듭제곱 계산

```python
def power(base, exponent):
    if exponent == 0:
        return 1

    return base * power(base, exponent - 1)

print(power(2, 4))
```

실행 결과

```
16
```

exponent가 0이 될 때까지 재귀 호출하며,
반환되는 값에 base를 곱하여 결과를 구한다.

### 9. 리스트에 저장된 숫자의 합

```python
def arr_sum(arr, n):
    if n <= 0:
        return 0

    return arr[n - 1] + arr_sum(arr, n - 1)

arr = [1, 2, 3, 4, 5]
print(arr_sum(arr, 5))
```

실행 결과

```
15
```

리스트의 마지막 요소부터 순서대로 접근하여
각 요소의 값을 더한다.

n이 0이 되면 더 이상 계산할 요소가 없으므로
0을 반환하고 재귀 호출을 종료한다.

### 10. 재귀 함수와 반복문의 차이

| 구분 | 재귀 함수 | 반복문 |
| --- | --- | --- |
| 실행 방식 | 자기 자신을 호출 | 코드 블록을 반복 실행 |
| 종료 방식 | 종료 조건과 return | 반복 조건 |
| 메모리 | 함수 호출 정보가 쌓임 | 일반적으로 적게 사용 |
| 대표 활용 | 팩토리얼, 거듭제곱 | 구구단, 반복 출력 |

### 11. 학습 내용 정리

- 재귀 함수는 함수 내부에서 자기 자신을 호출한다.
- 재귀 함수에는 반드시 적절한 종료 조건이 필요하다.
- 재귀 호출의 위치에 따라 출력 순서가 달라진다.
- 호출된 함수는 마지막에 호출된 함수부터 반환된다.
- 반복문과 재귀 함수로 같은 기능을 구현할 수 있다.
- 재귀 함수는 합계, 팩토리얼, 거듭제곱 등에 활용된다.

## 11월 12일 - 이진 트리(Binary Tree)

### 1. 이진 트리의 기본 개념

이진 트리는 데이터를 계층적으로 연결하는 비선형 자료구조이다.
각각의 노드는 최대 두 개의 자식 노드를 가질 수 있으며,
왼쪽과 오른쪽으로 구분하여 연결한다.

| 구성 요소 | 역할 |
| --- | --- |
| root | 트리의 시작점이 되는 노드 |
| data | 노드에 저장되는 데이터 |
| left | 왼쪽 자식 노드와 연결 |
| right | 오른쪽 자식 노드와 연결 |

### 2. 노드 클래스 정의

```python
class tree_node:
    def __init__(self):
        self.data = None
        self.left = None
        self.right = None
```

tree_node 클래스를 사용하여 각각의 노드를 생성한다.
객체가 생성될 때 데이터와 왼쪽, 오른쪽 자식 노드의
초기값은 모두 None으로 설정된다.

### 3. 노드 생성과 연결

```python
# 루트 노드 생성
node1 = tree_node()
node1.data = "커피"

# 루트 노드의 자식 생성
node2 = tree_node()
node2.data = "우유"
node1.left = node2

node3 = tree_node()
node3.data = "주스"
node1.right = node3

# 하위 노드 생성
node4 = tree_node()
node4.data = "물"
node2.left = node4

node5 = tree_node()
node5.data = "콜라"
node2.right = node5

node6 = tree_node()
node6.data = "사이다"
node3.left = node6
```

먼저 커피를 저장한 루트 노드를 생성하고,
우유와 주스를 왼쪽과 오른쪽에 연결한다.

이후 우유와 주스에도 자식 노드를 연결하여
트리의 계층을 확장한다.

### 4. 생성된 이진 트리 구조

```
             커피
            /    \
          우유    주스
         /   \    /
        물   콜라 사이다
```

- 첫 번째 계층 : 커피
- 두 번째 계층 : 우유, 주스
- 세 번째 계층 : 물, 콜라, 사이다

### 5. 이진 트리의 데이터 출력

```python
print("=== 이진 트리 구조 ===")
print(node1.data)
print(node1.left.data, node1.right.data)
print(node1.left.left.data,
      node1.left.right.data,
      node1.right.left.data)
```

실행 결과

```
=== 이진 트리 구조 ===
커피
우유 주스
물 콜라 사이다
```

루트 노드에서 left와 right를 이용하여
하위 노드의 데이터에 접근할 수 있다.

예를 들어 node1.left.right.data는
커피의 왼쪽 자식인 우유를 거쳐
우유의 오른쪽 자식인 콜라를 출력한다.

### 6. 학습 내용 정리

- 이진 트리는 계층적인 구조를 가진 자료구조이다.
- 하나의 노드는 최대 두 개의 자식 노드를 가질 수 있다.
- 클래스를 이용하여 각각의 노드를 생성할 수 있다.
- left와 right를 통해 노드 사이의 연결 관계를 설정한다.
- data를 이용하여 해당 노드에 저장된 값을 확인한다.