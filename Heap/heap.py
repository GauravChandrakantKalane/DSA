# Heap is the data structure that is the complete binary tree
# Complete Binary Tree is the tree which has all it's level complete i.e have 2 nodes except the last level and also the filing starts from the left child node
# Heap is Represented using  an array
# Heap always follows either Max Heap or Min Heap property
# Max Heap means the parent Node is greater than the child Nodes and vice-versa for the Min Heap
# with build in the data structure it is represented using priority Queue

class Heap:
    def __init__(self):
        self.arr = [None] * 100
        self.size = -1
    
    # Create an Heap
    def createHeap(self,data):
        self.size += 1
        self.arr[self.size] = data
        index = self.size
        while(index > 0):
            parentIndex = (index - 1) // 2
            if(self.arr[parentIndex] < self.arr[index]):
                temp = self.arr[parentIndex]
                self.arr[parentIndex] = self.arr[index]
                self.arr[index] = temp
                index = parentIndex
            else:
                return
    
    # Delete from Heap
    def deleteFromHeap(self):
        if(self.size == -1):
            return -1
        val = self.arr[0]
        self.arr[0] = self.arr[self.size]
        self.arr[self.size] = None
        self.size -= 1
        index = 0
        while(index < self.size):
            largest = index
            leftIndex = 2*index + 1
            rightIndex = 2*index + 2

            if(leftIndex < self.size and self.arr[leftIndex] > self.arr[index]):
                largest = leftIndex
            if(rightIndex < self.size and self.arr[rightIndex] > self.arr[index]):
                largest = rightIndex
            if(largest == index):
                break
            temp = self.arr[largest]
            self.arr[largest] = self.arr[index]
            self.arr[index] = temp
            index = largest
        return val            
