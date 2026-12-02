# 이준서 202630126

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