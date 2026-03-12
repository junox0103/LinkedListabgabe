from requests import head


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __iter__(self):
        self.current = self
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration

        data = self.current.data
        self.current = self.current.next
        return data
    
    def add_to_end(self, data):
        new_node = Node(data)
        if self.next is None:
            self.next = new_node
        else:
            current = self.next
            while current.next is not None:
                current = current.next
            current.next = new_node 
    def add_to_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.next
        self.next = new_node

    def print_list(head):
        current = head
        elements = []
        while current is not None:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements) + " -> None")

    def add_after(self, target_data, data):
        new_node = Node(data)
        current = self
        while current is not None:
            if current.data == target_data:
                new_node.next = current.next
                current.next = new_node
                return
            current = current.next
        print(f"Element {target_data} nicht gefunden.")
    
    def delete_element(self, target_data):
        current = self
        previous = None
        while current is not None:
            if current.data == target_data:
                if previous is None:
                    # Das zu löschende Element ist das erste Element
                    self.data = current.next.data if current.next else None
                    self.next = current.next.next if current.next else None
                else:
                    previous.next = current.next
                return
            previous = current
            current = current.next
        print(f"Element {target_data} nicht gefunden.")

    def search_element(self, target_data):
        current = self
        while current is not None:
            if current.data == target_data:
                print(f"Element {target_data} gefunden.")
                return True
            current = current.next
        print(f"Element {target_data} nicht gefunden.")
        return False

def filllistwithrandomnumbers(n):
    import random
    liste = []
    for _ in range(n):
        node = Node(random.randint(1, 100))
        liste.append(node)
    for i in range(len(liste) - 1):
        liste[i].next = liste[i + 1]
    liste[0].print_list()
    return liste[0]



def main():
    print("Wie groß soll die Liste sein?")
    x = int(input())
    node=filllistwithrandomnumbers(x)
    while True:
        print("1=Element am Ende hinzufügen")
        print("2=Element am Anfang hinzufügen")
        print("3=Element nach einem bestimmten Element hinzufügen")
        print("4=Element löschen")
        print("5=Element suchen")
        print("6=Erstes Element der Liste ausgeben")
        print("7=Letztes Element der Liste ausgeben")
        print("8=Ganze Liste ausgeben")

        print("Was wollen Sie machen?")
        x = int(input())
        if x == 1:
            print("Element am Ende hinzufügen")
            node.add_to_end(int(input("Geben Sie die Zahl ein, die Sie hinzufügen möchten: "))) 
        elif x == 2:
            print("Element am Anfang hinzufügen")
            node.add_to_beginning(int(input("Geben Sie die Zahl ein, die Sie hinzufügen möchten: ")))
        elif x == 3:
            print("Element nach einem bestimmten Element hinzufügen")
            node.add_after(int(input("Geben Sie die Zahl ein, nach der Sie hinzufügen möchten: ")), int(input("Geben Sie die Zahl ein, die Sie hinzufügen möchten: ")))
        elif x == 4:
            print("Element löschen")
            node.delete_element(int(input("Geben Sie die Zahl ein, die Sie löschen möchten: ")))
        elif x == 5:
            print("Element suchen")
            node.search_element(int(input("Geben Sie die Zahl ein, die Sie suchen möchten: "))) 
        elif x == 6:
            print("Erstes Element der Liste ausgeben")
            print(node.data)
        elif x == 7:
            print("Letztes Element der Liste ausgeben")
            current = node
            while current.next is not None:
                current = current.next
            print(current.data)
        elif x == 8:
            print("Ganze Liste ausgeben")
            node.print_list()


if __name__ == "__main__":
    main()