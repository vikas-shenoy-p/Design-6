#Method 1 - Map+regular sort - N+NlogN  - Store in a map, then go through it all to get things starting with input entered, 
#then sort all of it for top 3

#Method 2 - Map+Min heap size k=3 - N+N - Store in a map, then go through all ele in whole map it all to get things starting with input entered, 
#then get top 3 using a min heap of size 3 so Nlog3=>N
# class Pair:

#     def __init__(self,sentence,count):
#         self.sentence=sentence
#         self.count=count

#     def __lt__(self, other):    # True if self is WORSE than other (worse goes on top of the min-heap and is deleted first)
#         if self.count == other.count:
#             return self.sentence > other.sentence   # tie: the alphabetically larger one is worse (the smaller must stay, since it comes first in res)
#         return self.count < other.count             # fewer times is worse (we keep the higher counts)

# class AutocompleteSystem:
#     def __init__(self, sentences: list[str], times: list[int]):
#         self.m={}
#         for s,t in zip(sentences,times): #to quickly lookup times, put them to a hashmap
#             self.m[s]=self.m.get(s,0)+t
#         self.search=''

#     def input(self, c: str) -> list[str]:
#         if c=='#': #if end of search - not found it, so add to map 
            
#             self.m[self.search]=self.m.get(self.search,0)+1
#             self.search='' #and reset search string to empty
#             return []
#         self.search+=c
#         h=[]
#         for sentence,time in self.m.items(): #need to check the whole map and collect all of them so O(N)
#             if sentence.startswith(self.search):
#                 heapq.heappush(h,Pair(sentence,time)) #make a pair object of current sentence and time, needed to override the __lt__ of heap
#                 if len(h)>3: #min heap -> sorting is Nlogk (k=3)=> N
        #             heapq.heappop(h)
        # res=[]
        # while h:
        #     res.append(heapq.heappop(h).sentence)
        # return res[::-1] #min heap, we want bigger 1st so reverse the res


#Method 3 - Map+Min heap size k=3+Trie - n (length of search input, n<<<<<<N) - Store in a map,
#also same time build Trie with each node having all words possible at this node in a startswith list 
#then go to the node in the trie, get all ele of starstwith list and put in a min heap of size k=3
# import heapq

# class Pair:
#     def __init__(self, sentence, count):
#         self.sentence = sentence
#         self.count = count

#     def __lt__(self, other):                     # True if self is WORSE (worse goes on top and is removed first)
#         if self.count == other.count:
#             return self.sentence > other.sentence
#         return self.count < other.count

# class TrieNode:
#     def __init__(self):
#         self.children = [None for _ in range(27)]   # 'a'-'z' → 0-25, ' ' → 26
#         self.startsWith = []                        # every sentence with this node's prefix

# class AutocompleteSystem:
#     def __init__(self, sentences: list[str], times: list[int]):
#         self.m = {}
#         self.root = TrieNode()
#         for s, t in zip(sentences, times):
#             if s not in self.m:
#                 self.insert(s)                      # add to the Trie only once per sentence
#             self.m[s] = self.m.get(s, 0) + t
#         self.search = ''
#         self.curr = self.root                       # the node for what's been typed so far

#     def idx(self, ch):
#         return 26 if ch == ' ' else ord(ch) - ord('a')

#     def insert(self, sentence):
#         node = self.root
#         for ch in sentence:
#             i = self.idx(ch)
#             if not node.children[i]:
#                 node.children[i] = TrieNode()
#             node = node.children[i]
#             node.startsWith.append(sentence)        # this sentence has this node's prefix

#     def input(self, c: str) -> list[str]:
#         if c == '#':
#             if self.search not in self.m:           # a new sentence: add it to the Trie
#                 self.insert(self.search)
#             self.m[self.search] = self.m.get(self.search, 0) + 1
#             self.search = ''
#             self.curr = self.root
#             return []

#         self.search += c
#         if self.curr:                               # move one step down for the new character
#             self.curr = self.curr.children[self.idx(c)]
#         if not self.curr:                           # nothing has this prefix (it stays None until '#')
#             return []

#         h = []
#         for sentence in self.curr.startsWith:       # only the sentences with this prefix
#             heapq.heappush(h, Pair(sentence, self.m[sentence]))
#             if len(h) > 3:
#                 heapq.heappop(h)
#         res = []
#         while h:
#             res.append(heapq.heappop(h).sentence)
#         return res[::-1]

# Method 4 - Map + Trie, where each node stores only its top 3 (sorted) - O(1)
# Map: sentence -> count. Trie: each node keeps the best 3 sentences with that prefix, best first.
# Typing a character: move one node down and return node.top - O(1), no heap needed.
# '#' (saving a sentence): update its count, then walk ITS path in the Trie. At each node, add it to top
#     (if it isn't already there), re-sort (count desc, then alphabetical), and if the size is 4, drop the last.
class TrieNode:
    def __init__(self):
        self.children = [None for _ in range(27)]   # 'a'-'z' → 0-25, ' ' → 26
        self.top = []                               # the best 3 sentences with this prefix, best first

class AutocompleteSystem:
    def __init__(self, sentences: list[str], times: list[int]):
        self.m = {}
        self.root = TrieNode()
        for s, t in zip(sentences, times):
            self.m[s] = self.m.get(s, 0) + t
        for s in self.m:                            # add each sentence once, using its final count
            self.update(s)
        self.search = ''
        self.curr = self.root

    def idx(self, ch):
        return 26 if ch == ' ' else ord(ch) - ord('a')

    def update(self, sentence):
        # walk this sentence's path and refresh the top 3 at every node along it
        node = self.root
        for ch in sentence:
            i = self.idx(ch)
            if not node.children[i]:
                node.children[i] = TrieNode()
            node = node.children[i]
            if sentence not in node.top:
                node.top.append(sentence)
            node.top.sort(key=lambda s: (-self.m[s], s))   # count high → low, then alphabetical
            if len(node.top) > 3:
                node.top.pop()                              # drop the worst (it's last after sorting)

    def input(self, c: str) -> list[str]:
        if c == '#':
            self.m[self.search] = self.m.get(self.search, 0) + 1
            self.update(self.search)                # its count changed: refresh its path
            self.search = ''
            self.curr = self.root
            return []

        self.search += c
        if self.curr:
            self.curr = self.curr.children[self.idx(c)]
        if not self.curr:
            return []
        return self.curr.top                        # already the best 3, in order
