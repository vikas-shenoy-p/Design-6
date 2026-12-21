#Method 1 - Map+regular sort - N+NlogN  - Store in a map, then go through it all to get things starting with input entered, 
#then sort all of it for top 3

#Method 2 - Map+Min heap size k=3 - N+N - Store in a map, then go through it all to get things starting with input entered, 
#then get top 3 using a min heap of size 3 so Nlog3=>N
class Pair:

    def __init__(self,sentence,count):
        self.sentence=sentence
        self.count=count

    def __lt__(self, other):    # True if self is WORSE than other (worse goes on top of the min-heap and is deleted first)
        if self.count == other.count:
            return self.sentence > other.sentence   # tie: the alphabetically larger one is worse (the smaller must stay, since it comes first in res)
        return self.count < other.count             # fewer times is worse (we keep the higher counts)

class AutocompleteSystem:
    def __init__(self, sentences: list[str], times: list[int]):
        self.m={}
        for s,t in zip(sentences,times): #to quickly lookup times, put them to a hashmap
            self.m[s]=self.m.get(s,0)+t
        self.search=''

    def input(self, c: str) -> list[str]:
        if c=='#': #if end of search - not found it, so add to map 
            
            self.m[self.search]=self.m.get(self.search,0)+1
            self.search='' #and reset search string to empty
            return []
        self.search+=c
        h=[]
        for sentence,time in self.m.items(): #need to check the whole map and collect all of them so O(N)
            if sentence.startswith(self.search):
                heapq.heappush(h,Pair(sentence,time)) #make a pair object of current sentence and time, needed to override the __lt__ of heap
                if len(h)>3: #min heap -> sorting is Nlogk (k=3)=> N
                    heapq.heappop(h)
        res=[]
        while h:
            res.append(heapq.heappop(h).sentence)
        return res[::-1] #min heap, we want bigger 1st so reverse the res
        
