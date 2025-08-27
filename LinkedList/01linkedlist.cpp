

// #include <iostream>
// using namespace std;
// #include <vector>




// class Node {
//     public :
//     int val;
//     Node* next;
//     Node (int data , Node* nextNode){
//         val  = data;
//         next = nextNode;
//     };
//     Node (int data){
//         val = data;
//         next = nullptr;
//     }
    
// };

// class LinkedList{
//     public:
//     Node* head;
//     void insertFront (int value ) {
//         cout <<"inserting front"<< endl;
//         Node* newNode = new Node(value);
//         newNode->next = head;
//         head = newNode;
        
//     }
//     int getHeadValue (){
//         cout <<"getting head value"<< endl;
//         if (head == NULL){
//             return -1;
//         }else {
//             return head->val;
//         }
//     }
// };

// int main (){
    
//     LinkedList* list = new LinkedList();
//     list -> insertFront (2);
//     cout << "gettinng front value main "<< list->getHeadValue()<<endl;
    
//     list->insertFront (56);
//     cout << "gettinng front value main "<< list->getHeadValue()<<endl;
    
//     return 0;
// }












// // #include <iostream>
// // using namespace std;

// // class Node {
// //     public:
// //     int value;
// //     Node* next;
    
// //     // Constructor to initialize the node with a given value
// //     Node(int val): value(val), next(nullptr) {}
// // };

// // class LinkedList {
// //     public:
// //     Node* head;
    
// //     void insertFront(int value) {
// //         cout << "Inserting " << value << '\n';
        
// //         // Step 1: Create a new Node
// //         Node* newNode = new Node(value);
        
// //         // Step 2: Set next of newNode to the current head
// //         newNode -> next = head;
        
// //         // Step 3: Set newNode as the head
// //         head = newNode;
// //     }
    
// //     int getHeadValue() {
// //         if (head == NULL) {
// //             return -1;
// //         } else {
// //             return head -> value;
// //         }
// //     }
// // };

// // int main() {
// //     LinkedList* list = new LinkedList();
// //     list -> insertFront(3);
// //     cout << "The value at the head is: " << list -> getHeadValue() << '\n';
    
// //     list -> insertFront(2);
// //     cout << "The value at the head is: " << list -> getHeadValue() << '\n';
    
// // }
































































#include <iostream>
using namespace std;
class Node {
    public :
    int val;
    Node* next;
    
    Node(int data , Node* nextNode){
        val = data;
        next = nextNode;
    };
    Node(int data ){
        val = data;
        next = nullptr;
    };
};

class LinkedList {
    
    public :
    Node* head;
    
    void insertAtFront (int data){
        Node* newNode = new Node(data);
        newNode->next  = head;
        head=newNode;
        
    };
    int getFront (){
        if (head == NULL){
            return -1;
        }else {
            return head->val;
        }
    };
    
    void insertAtEnd (int data){
        Node* newNode = new Node (data);
        
        Node* current = head;
        
        if (head == NULL){
            head = newNode ;
            return;
        };
        while (current->next != NULL){
            current  = current->next;
        };
        current->next = newNode;
        
    };
    int getLastValue (){
        if (head == NULL){
            return -1;
        };
        Node* current = head ;
        while (current->next != NULL){
            current = current ->next;
        };
        return current->val;
    }
    
    
};


int main() {
    int n;
    cin >> n;
    
    LinkedList* list = new LinkedList();
    
    int x;
    for (int i = 0; i < n; i++) {
        cin >> x;
        list -> insertAtEnd(x);
        cout << list -> getLastValue() << ' ';
    }
}







// #include <iostream>
// using namespace std;

// class Node {
//     public:
//     int value;
//     Node* next;
    
//     // Constructor to initialize the node with a given value
//     Node(int val): value(val), next(nullptr) {}
// };

// class LinkedList {
//     public:
//     Node* head;
    
//     void insertAtEnd(int value) {
//         // Create a new Node with inital value as value
//         Node* newNode =new Node (value);
//         Node* current = head;
        
//         // If there are no nodes in the linked list
//         // Set the new node as head and return
//         if (head == NULL) {
//             head = newNode;
//             return;
//         }
        
//         // Iterate to the end of list
//         while (current -> next != NULL) {
//             current = current -> next;
//         }
        
//         // Set the next of last value to the new Node
//         current -> next = newNode;
//     }
    
//     int getLastValue() {
//         if (head == NULL) {
//             return -1;
//         } else {
//             Node* current = head;
//             while (current -> next != NULL) {
//                 current = current -> next;
//             }
//             return current -> value;
//         }
//     }
// };

// int main() {
//     int n;
//     cin >> n;
    
//     LinkedList* list = new LinkedList();
    
//     int x;
//     for (int i = 0; i < n; i++) {
//         cin >> x;
//         list -> insertAtEnd(x);
//         cout << list -> getLastValue() << ' ';
//     }
// }

















class LinkedList {
    public:
    Node* head;
    
    // Create the Node tail
    Node* tail;
    // ____ _____;

    void insertAtEnd(int value) {
        Node* newNode = new Node(value);
        
        // If there are no nodes in the linked list
        // Set the new node as head and return
        if (head == NULL) {
            head = newNode;
            tail = newNode;
            return;
        }
        
        // Set next of tail to the new Node
        tail->next = newNode;
        
        // Set new Node as the new tail
    tail=newNode    ;
    }

  
    void printValues() {
        if (head == NULL) {
            return;
        } else {
            Node* current = head;
            while (current != NULL) {
                cout << current -> value << ' ';
                current = current -> next;
            }
            cout << '\n';
        }
    }
};