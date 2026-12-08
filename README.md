# 202630126 이준서

## 12월 3일 - 정렬 알고리즘(Sorting Algorithm)

### 1. 정렬 알고리즘의 개념

정렬은 여러 데이터를 일정한 기준에 따라
순서대로 배치하는 방법이다.

- 오름차순 : 작은 값부터 큰 값 순서로 정렬
- 내림차순 : 큰 값부터 작은 값 순서로 정렬

### 2. 정렬 알고리즘의 종류

| 종류 | 정렬 방식 |
| --- | --- |
| 선택 정렬 | 가장 작은 값을 찾아 현재 위치와 교환 |
| 삽입 정렬 | 정렬된 구간에서 알맞은 위치에 데이터 삽입 |
| 버블 정렬 | 인접한 두 데이터를 비교하여 위치 교환 |
| 퀵 정렬 | 기준값을 중심으로 데이터를 분리하고 재귀적으로 정렬 |

### 3. 가우스의 합계 공식

연속된 자연수의 합은 처음 숫자와 마지막 숫자를
이용하여 간단하게 계산할 수 있다.

1부터 10까지의 합을 구하는 경우

```
1 + 10 = 11
2 +  9 = 11
3 +  8 = 11
4 +  7 = 11
5 +  6 = 11

11 × 5 = 55
```

1부터 n까지의 합을 구하는 공식은 다음과 같다.

```
n * (n + 1) / 2
```

반복문을 사용하지 않고도 합계를 계산할 수 있다.

### 4. 평균값과 중앙값

평균값은 모든 데이터의 합을 데이터의 개수로
나눈 값이다.

중앙값은 데이터를 크기순으로 정렬했을 때
가운데에 위치하는 값이다.

- 데이터 개수가 홀수 : 가운데 값
- 데이터 개수가 짝수 : 가운데 두 값의 평균

```
정렬 전 : [5, 2, 9, 1, 15, 6]
정렬 후 : [1, 2, 5, 6, 9, 15]

평균값 : 38 / 6 = 약 6.33
중앙값 : (5 + 6) / 2 = 5.5
```

### 5. 배열에서 최솟값의 위치 찾기

선택 정렬을 구현하기 위해 먼저 배열에서
가장 작은 값의 인덱스를 찾는 함수를 작성한다.

```python
def min_inex(arr):
    min_idx = 0

    for i in range(1, len(arr)):
        if arr[i] < arr[min_idx]:
            min_idx = i

    return min_idx

test_arr = [5, 2, 9, 1, 15, 6]
foo = min_inex(test_arr)

print(test_arr[foo])
```

실행 결과

```
1
```

- min_idx : 현재까지 발견한 최솟값의 위치
- arr[i] : 비교할 데이터
- return min_idx : 최솟값의 인덱스를 반환

함수는 최솟값 자체가 아닌 최솟값의 위치를 반환한다.

### 6. 새로운 리스트를 이용한 선택 정렬

가장 작은 값을 찾아 새로운 리스트에 추가하고,
기존 리스트에서 해당 값을 삭제하는 과정을 반복한다.

```python
test_arr = [5, 2, 9, 1, 15, 6]
after = []

for _ in range(len(test_arr)):
    foo = min_inex(test_arr)
    after.append(test_arr[foo])
    del test_arr[foo]

print(after)
```

실행 결과

```
[1, 2, 5, 6, 9, 15]
```

- after = [] : 정렬 결과를 저장할 빈 리스트
- append() : 리스트의 마지막에 데이터 추가
- del : 기존 리스트에서 해당 데이터 삭제

리스트의 크기를 미리 지정하지 않고 빈 리스트를
생성하면 필요한 만큼 데이터를 추가할 수 있다.

단, 이 방식은 기존 리스트의 데이터를 삭제하므로
원본 리스트가 비어 있게 된다.

### 7. 선택 정렬(Selection Sort)

별도의 리스트를 생성하지 않고 기존 리스트 내부의
데이터 위치를 교환하여 정렬하는 방법이다.

```python
def selection_sort(arr):
    n = len(arr)

    for i in range(0, n - 1):
        min_index = i

        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr

test_arr = [5, 2, 9, 1, 15, 6]

print("before:", test_arr)
print("after:", selection_sort(test_arr))
```

실행 결과

```
before: [5, 2, 9, 1, 15, 6]
after: [1, 2, 5, 6, 9, 15]
```

#### 선택 정렬의 진행 과정

```
초기 상태 : [5, 2, 9, 1, 15, 6]
1회차     : [1, 2, 9, 5, 15, 6]
2회차     : [1, 2, 9, 5, 15, 6]
3회차     : [1, 2, 5, 9, 15, 6]
4회차     : [1, 2, 5, 6, 15, 9]
5회차     : [1, 2, 5, 6, 9, 15]
```

비교가 끝난 후 최솟값과 현재 위치의 값을 교환한다.
이 과정을 반복하면 앞쪽부터 정렬이 완료된다.

### 8. 삽입 정렬(Insertion Sort)

두 번째 데이터부터 시작하여 앞쪽에 있는 데이터와
비교하면서 올바른 위치로 이동시키는 정렬 방법이다.

```python
def insertion_sort(arr):
    for i in range(1, len(arr)):
        for j in range(i, 0, -1):
            if arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
            else:
                break

    return arr

before = [31, 5, 9, 12, 15]

print("before:", before)
after = insertion_sort(before)
print("after:", after)
```

실행 결과

```
before: [31, 5, 9, 12, 15]
after: [5, 9, 12, 15, 31]
```

- i : 현재 정렬할 데이터의 위치
- j : 앞쪽 데이터와 비교할 위치
- range(i, 0, -1) : 뒤에서 앞으로 이동
- break : 알맞은 위치에 도달하면 비교 종료

#### 삽입 정렬의 진행 과정

```
초기 상태 : [31, 5, 9, 12, 15]
1회차     : [5, 31, 9, 12, 15]
2회차     : [5, 9, 31, 12, 15]
3회차     : [5, 9, 12, 31, 15]
4회차     : [5, 9, 12, 15, 31]
```

### 9. 선택 정렬과 삽입 정렬의 차이

| 구분 | 선택 정렬 | 삽입 정렬 |
| --- | --- | --- |
| 기준 | 정렬되지 않은 구간의 최솟값 | 현재 선택한 데이터 |
| 비교 방법 | 뒤쪽 데이터 전체 비교 | 앞쪽 데이터와 비교 |
| 교환 방식 | 최솟값과 현재 값 교환 | 인접한 데이터 교환 |
| 최선의 시간 복잡도 | O(n²) | O(n) |
| 최악의 시간 복잡도 | O(n²) | O(n²) |

### 10. 학습 내용 정리

- 정렬은 데이터를 일정한 기준에 따라 나열하는 과정이다.
- 최솟값의 인덱스를 찾아 데이터의 위치를 교환할 수 있다.
- 선택 정렬은 가장 작은 데이터부터 순서대로 배치한다.
- 삽입 정렬은 이미 정렬된 구간에 데이터를 삽입한다.
- 파이썬에서는 별도의 임시 변수 없이 두 값을 교환할 수 있다.
- 정렬된 데이터를 이용하여 중앙값을 구할 수 있다.

---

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