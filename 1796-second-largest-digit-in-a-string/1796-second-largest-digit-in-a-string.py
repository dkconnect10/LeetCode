class Solution:
    def heapify_up(self,heap):
        n = len(heap)
        end = n-1
        
        while end!=0:
            parent = (end-1)//2
            
            if heap[parent]>heap[end]:
                heap[parent],heap[end]=heap[end],heap[parent]
                end=parent
            else:
                break

    def heapify_down(self,heap,curr):
        n = len(heap)
        
        while True:
            left = curr*2+1
            right = curr*2+2
            
            if left>=n:
                break
            
            if right>=n:
                if heap[left]<heap[curr]:
                    heap[curr],heap[left]=heap[left],heap[curr]
                    curr=left
                else:
                    break
            else:
                if heap[left]<heap[right]:
                    if heap[curr]>heap[left]:
                       heap[curr],heap[left]=heap[left],heap[curr]
                       curr=left
                    else:
                        break
                else:
                    if heap[curr]>heap[right]:
                       heap[curr],heap[right]=heap[right],heap[curr]
                       curr=right
                    else:
                        break
                
                
    def secondHighest(self, s: str) -> int:
        heap = []

        for i in s:
            if i.isdigit() and i not in heap:
                if len(heap)==2:
                    if heap[0]<i:
                        heap[0]=i
                        self.heapify_down(heap,0)
                    else:
                        continue
                else:
                    heap.append(i)
                    self.heapify_up(heap)
        if len(heap)>1:
            return int(heap[0])
        return -1 