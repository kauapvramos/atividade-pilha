from typing import Any, List


class Stack:

    def __init__(self) -> None:
        self.__data: List[Any] = []

    def push(self, elemento: Any) -> None:
        self.__data.append(elemento)

    def __repr__(self) -> str:
        return str(self.__data)

    def remover(self) -> Any:
        if len(self.__data) == 0:
            print("Lista Vazia")
            return None
        else:
            item = self.__data.pop()
            print("Item removido:", item)
            return item

    def pop(self) -> Any:
        if not self.__data:
            return None
        return self.__data.pop()

    def is_empty(self) -> bool:
        return len(self.__data) == 0

    def tamanho(self) -> int:
        return len(self.__data)

    def peek(self) -> Any:
        if not self.__data:
            return None
        return self.__data[-1]


if __name__ == "__main__":

    pilha = Stack()

    pilha.push("Livro 1")
    pilha.push("Livro 2")
    pilha.push("Livro 3")
    pilha.push("Livro 4")

    print("Pilha:", pilha)

    pilha.remover()

    print("Pilha após remover:", pilha)

    print("Tamanho:", pilha.tamanho())

    print("Está vazia?", pilha.is_empty())

    print("Topo da pilha:", pilha.peek())