"""AlgoTutor – guided, interactive algorithm lessons.
Run: py -m streamlit run app.py
Requires the original sorting.py, searching.py, pathfinding.py,
graph_algorithms.py and mathematical.py in the same folder.
"""
import math
import inspect
import textwrap
import time
import heapq
from collections import deque

import matplotlib.pyplot as plt
import streamlit as st

from sorting import bubble_sort, selection_sort, insertion_sort, merge_sort, quick_sort, heap_sort
from searching import linear_search, binary_search, jump_search
from pathfinding import bfs, dfs, dijkstra, a_star
from graph_algorithms import prims, kruskals
from mathematical import euclidean_gcd, sieve_of_eratosthenes

st.set_page_config(page_title="AlgoTutor | Learn algorithms visually", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

ALGORITHMS = {
    "Sorting": {"Bubble Sort": bubble_sort, "Selection Sort": selection_sort,
                "Insertion Sort": insertion_sort, "Merge Sort": merge_sort,
                "Quick Sort": quick_sort, "Heap Sort": heap_sort},
    "Searching": {"Linear Search": linear_search, "Binary Search": binary_search,
                  "Jump Search": jump_search},
    "Pathfinding": {"BFS": bfs, "DFS": dfs, "Dijkstra": dijkstra, "A*": a_star},
    "Graph Algorithms": {"Prim's MST": prims, "Kruskal's MST": kruskals},
    "Mathematical": {"Euclidean GCD": euclidean_gcd,
                     "Sieve of Eratosthenes": sieve_of_eratosthenes},
}

INFO = {
    "Bubble Sort": ("O(n²)", "O(1)", "Repeatedly compare neighbouring elements, swapping any pair in the wrong order."),
    "Selection Sort": ("O(n²)", "O(1)", "Find the smallest remaining value and place it at the front of the unsorted portion."),
    "Insertion Sort": ("O(n²)", "O(1)", "Build a sorted prefix by inserting each new value where it belongs."),
    "Merge Sort": ("O(n log n)", "O(n)", "Divide the array into smaller pieces, then merge the pieces in sorted order."),
    "Quick Sort": ("O(n log n) average", "O(log n) average", "Choose a pivot, split values into groups, and recursively sort each group."),
    "Heap Sort": ("O(n log n)", "O(1)", "Build a max-heap, repeatedly extract its largest value, and restore the heap."),
    "Linear Search": ("O(n)", "O(1)", "Inspect values one at a time until the target is found."),
    "Binary Search": ("O(log n)", "O(1)", "On a sorted array, repeatedly discard half the remaining search interval."),
    "Jump Search": ("O(√n)", "O(1)", "Jump ahead in blocks of roughly √n, then scan the matching block."),
    "BFS": ("O(V + E)", "O(V)", "Explore nodes level by level using a queue; this finds shortest paths in unweighted graphs."),
    "DFS": ("O(V + E)", "O(V)", "Follow one branch deeply using a stack before exploring other branches."),
    "Dijkstra": ("O((V + E) log V)", "O(V + E)", "Expand the lowest-cost reachable node to find shortest paths with nonnegative edge weights."),
    "A*": ("Depends on heuristic", "O(V)", "Use the cost so far plus an estimate of the remaining cost to guide shortest-path search."),
    "Prim's MST": ("O(E log V)", "O(V + E)", "Grow a minimum spanning tree by repeatedly adding the lightest edge to a new node."),
    "Kruskal's MST": ("O(E log E)", "O(V + E)", "Consider edges from lightest to heaviest, accepting only those that do not form cycles."),
    "Euclidean GCD": ("O(log min(a,b))", "O(1)", "Use repeated remainders to find the greatest common divisor."),
    "Sieve of Eratosthenes": ("O(n log log n)", "O(n)", "Mark multiples of each prime to identify all primes up to a limit."),
}

CSS = """
<style>
:root {color-scheme: dark;}
.stApp {background: radial-gradient(circle at 90% 0%, #132643 0, #0b1220 39%, #090f1b 100%); color: #e2e8f0;}
[data-testid="stSidebar"] {background: #101b2e; border-right: 1px solid #25334c;}
[data-testid="stSidebar"] * {color: #e2e8f0;}
.block-container {padding-top: 1.65rem; max-width: 1440px;}
h1,h2,h3 {color:#f8fafc !important; letter-spacing: -.025em;}
[data-testid="stMetric"] {background: #132137; border: 1px solid #2b3e5b; border-radius: 13px; padding: 12px 16px;}
[data-testid="stMetricValue"] {font-size: 1.5rem; color: #93c5fd;}
.stButton > button {border-radius: 10px; font-weight: 650; border: 1px solid #375071;}
.stButton > button[kind="primary"] {background:#2563eb; border:1px solid #3b82f6; color:white;}
[data-testid="stSelectbox"], [data-testid="stTextInput"] {border-radius: 10px;}
.lesson-card {background: #142139; border: 1px solid #2c405d; border-radius: 16px; padding: 20px 23px; margin-bottom: 14px;}
.eyebrow {color:#93c5fd; font-weight:800; font-size: .78rem; letter-spacing:.12em; text-transform: uppercase;}
.lesson-card p {color:#dbeafe; line-height: 1.8; font-size: 1.15rem;}
.subtitle {color:#9fb1cc; margin-top:-9px; margin-bottom:22px;}
 .steps-tag {font-size:.98rem; color:#a4b4cc;}
/* Accessible lesson typography and roomy controls */
[data-testid="stAlert"] p {font-size:1.12rem !important; line-height:1.8 !important;}
[data-testid="stCaptionContainer"] p {font-size:.92rem !important;}
.stButton > button {min-height:3.05rem; font-size:1.02rem;}
.stMarkdown p, [data-testid="stMarkdownContainer"] p {line-height:1.7;}
.teacher-title {font-size:1.55rem; font-weight:800; color:#f8fafc; margin:.25rem 0 .75rem;}
.teacher-body {font-size:1.17rem; color:#e2e8f0; line-height:1.9;}
.teacher-why {font-size:1.08rem; color:#c7d8f2; line-height:1.8;}
.lesson-chip {display:inline-block; padding:6px 12px; border-radius:20px; color:#93c5fd; background:#1c3557; font-weight:750; margin-bottom:14px;}
.code-panel {background:#0b1527; border:1px solid #2c405d; padding:16px 18px; border-radius:14px; margin-top:10px;}
.code-line {padding:6px 9px; font-family:Consolas,monospace; color:#cbd5e1; font-size:1rem; white-space:pre-wrap; border-left:3px solid transparent;}
.code-line.current {background:#244468; color:#fff; border-left-color:#fbbf24; font-weight:700;}

</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# A trace records WHAT THE STUDENT SEES, not just the final answer.
# Each frame: numerical data / highlighted indices / explanation / optional metadata.
def frame(data, message, active=(), done=(), **extras):
    return {"data": list(data), "message": message, "active": list(active),
            "done": list(done), **extras}


def sorting_trace(name, values):
    a = values.copy()
    steps = [frame(a, f"Here is our input: {a}. Watch how {name} changes it.")]
    n = len(a)
    if name == "Bubble Sort":
        for i in range(n - 1):
            changed = False
            for j in range(n - i - 1):
                steps.append(frame(a, f"Compare {a[j]} and {a[j+1]}.", (j,j+1), range(n-i,n)))
                if a[j] > a[j+1]:
                    x,y = a[j],a[j+1]
                    a[j],a[j+1] = a[j+1],a[j]
                    changed = True
                    steps.append(frame(a, f"{x} > {y}, so we swap them.", (j,j+1), range(n-i,n)))
            if not changed:
                break
    elif name == "Selection Sort":
        for i in range(n):
            mi = i
            for j in range(i+1,n):
                steps.append(frame(a, f"Is {a[j]} smaller than the current minimum {a[mi]}?", (mi,j), range(i)))
                if a[j] < a[mi]: mi=j
            a[i],a[mi] = a[mi],a[i]
            steps.append(frame(a, f"Place the smallest remaining value at position {i}.", (i,), range(i+1)))
    elif name == "Insertion Sort":
        for i in range(1,n):
            key=a[i];j=i-1
            steps.append(frame(a, f"Insert {key} into the sorted prefix.", (i,), range(i)))
            while j>=0 and a[j]>key:
                a[j+1]=a[j]
                steps.append(frame(a, f"Shift {a[j]} one position to the right.", (j,j+1)))
                j-=1
            a[j+1]=key
            steps.append(frame(a, f"Insert {key} at position {j+1}.", (j+1,), range(i+1)))
    elif name == "Merge Sort":
        def merge(lo,hi):
            if hi-lo<=1: return
            mid=(lo+hi)//2
            steps.append(frame(a, f"Divide positions {lo}–{hi-1} into two halves.",range(lo,hi)))
            merge(lo,mid);merge(mid,hi)
            left=a[lo:mid];right=a[mid:hi];i=j=0;k=lo
            while i<len(left) and j<len(right):
                if left[i]<=right[j]: a[k]=left[i];i+=1
                else:a[k]=right[j];j+=1
                steps.append(frame(a, f"Merge the smaller next value into position {k}.",(k,)))
                k+=1
            while i<len(left):
                a[k]=left[i];i+=1
                steps.append(frame(a,f"Copy the remaining left-half value to position {k}.",(k,)))
                k+=1
            while j<len(right):
                a[k]=right[j];j+=1
                steps.append(frame(a,f"Copy the remaining right-half value to position {k}.",(k,)))
                k+=1
        merge(0,n)
    elif name == "Quick Sort":
        def quick(lo,hi):
            if lo>=hi:return
            pivot=a[hi];i=lo-1
            steps.append(frame(a,f"Use {pivot} as the pivot for positions {lo}–{hi}.",(hi,)))
            for j in range(lo,hi):
                steps.append(frame(a,f"Compare {a[j]} to pivot {pivot}.",(j,hi)))
                if a[j]<=pivot:
                    i+=1;a[i],a[j]=a[j],a[i]
                    steps.append(frame(a,f"Move a value ≤ {pivot} to the left partition.",(i,j)))
            a[i+1],a[hi]=a[hi],a[i+1]
            steps.append(frame(a,f"Place pivot {pivot} in its final position.",(i+1,)))
            quick(lo,i);quick(i+2,hi)
        quick(0,n-1)
    elif name == "Heap Sort":
        def heapify(size,root):
            while True:
                largest=root;l=2*root+1;r=2*root+2
                if l<size and a[l]>a[largest]:largest=l
                if r<size and a[r]>a[largest]:largest=r
                if largest==root:break
                a[root],a[largest]=a[largest],a[root]
                steps.append(frame(a,f"Restore max-heap: swap parent {root} with child {largest}.",(root,largest),range(size,n)))
                root=largest
        for i in range(n//2-1,-1,-1):heapify(n,i)
        steps.append(frame(a,"The largest value is now at the heap root.",(0,) if n else ()))
        for end in range(n-1,0,-1):
            a[0],a[end]=a[end],a[0]
            steps.append(frame(a,f"Move the heap maximum to sorted position {end}.",(0,end),range(end,n)))
            heapify(end,0)
    steps.append(frame(a, f"Done! The fully sorted array is {a}.",done=range(n)))
    return steps


def searching_trace(name, values, target):
    a=values.copy() if name=="Linear Search" else sorted(values)
    steps=[frame(a, "We keep the original order." if name=="Linear Search" else "First we sort the list for this search algorithm.")]
    found=-1
    if name=="Linear Search":
        for i,x in enumerate(a):
            steps.append(frame(a,f"Check index {i}: is {x} equal to {target}?",(i,)))
            if x==target:found=i;break
    elif name=="Binary Search":
        low=0;high=len(a)-1
        while low<=high:
            mid=(low+high)//2
            steps.append(frame(a,f"Search indices {low}–{high}; middle is {mid}, containing {a[mid]}.",(mid,)))
            if a[mid]==target:found=mid;break
            if a[mid]<target:
                steps.append(frame(a,f"{a[mid]} < {target}, so discard the left half.",range(low,mid+1)))
                low=mid+1
            else:
                steps.append(frame(a,f"{a[mid]} > {target}, so discard the right half.",range(mid,high+1)))
                high=mid-1
    else:
        n=len(a);jump=max(1,math.isqrt(n));prev=0;end=jump
        while prev<n and a[min(end,n)-1]<target:
            steps.append(frame(a,f"Jump ahead by {jump} positions: the target must be farther right.",(min(end,n)-1,)))
            prev=end;end+=jump
            if prev>=n:break
        for i in range(prev,min(end,n)):
            steps.append(frame(a,f"Scan index {i}, containing {a[i]}.",(i,)))
            if a[i]==target:found=i;break
    steps.append(frame(a, f"Found {target} at index {found}." if found>=0 else f"{target} does not appear in this list.", (found,) if found>=0 else ()))
    return steps

GRAPH={"A":["B","C"],"B":["A","D"],"C":["A","D"],"D":["B","C"]}
WEIGHTED={"A":[("B",3),("C",5)],"B":[("A",3),("D",4)],"C":[("A",5),("D",3)],"D":[("B",4),("C",3)]}
POSITIONS={"A":(0,0),"B":(2,0),"C":(0,3),"D":(3,3)}
MST_GRAPH={"A":[("B",2),("D",6)],"B":[("A",2),("C",3),("D",4)],"C":[("B",3),("D",1)],"D":[("A",6),("B",4),("C",1)]}

def graph_frame(message, visited=(), current=None, path=(), edges=(), cost=None):
    return {"message":message, "visited":list(visited),"current":current,
            "path":list(path),"edges":list(edges),"cost":cost}


def path_trace(name,start,goal):
    weighted=name in ("Dijkstra","A*")
    graph=WEIGHTED if weighted else GRAPH
    steps=[graph_frame(f"Start at {start}. We want to reach {goal}.",current=start)]
    parent={start:None};visited=[]
    if name in ("BFS","DFS"):
        fringe=deque([start]) if name=="BFS" else [start]
        seen={start}
        while fringe:
            node=fringe.popleft() if name=="BFS" else fringe.pop()
            visited.append(node)
            steps.append(graph_frame(f"Visit {node}. {'Queue' if name=='BFS' else 'Stack'} now contains {list(fringe)}.",visited,node))
            if node==goal:break
            for nxt in graph[node]:
                if nxt not in seen:
                    seen.add(nxt);parent[nxt]=node;fringe.append(nxt)
                    steps.append(graph_frame(f"Discover {nxt} from {node}; add it to our {'queue' if name=='BFS' else 'stack'}.",visited,node))
    else:
        distances={node:float('inf') for node in graph};distances[start]=0
        heap=[((math.dist(POSITIONS[start],POSITIONS[goal]) if name=="A*" else 0),0,start)]
        while heap:
            _,distance,node=heapq.heappop(heap)
            if distance!=distances[node]:continue
            visited.append(node)
            steps.append(graph_frame(f"Expand {node}; shortest known cost from {start} is {distance}.",visited,node,cost=distance))
            if node==goal:break
            for nxt,weight in graph[node]:
                candidate=distance+weight
                if candidate<distances[nxt]:
                    distances[nxt]=candidate;parent[nxt]=node
                    h=math.dist(POSITIONS[nxt],POSITIONS[goal]) if name=="A*" else 0
                    heapq.heappush(heap,(candidate+h,candidate,nxt))
                    steps.append(graph_frame(f"Improve the route to {nxt}: cost {candidate}; {'heuristic '+str(round(h,2)) if name=='A*' else 'enqueue new distance'}.",visited,node,cost=candidate))
    if goal in parent:
        path=[];node=goal
        while node is not None:path.append(node);node=parent[node]
        path.reverse()
        msg=f"Reached {goal}. {'Path' if name=='DFS' else 'Shortest path'}: {' → '.join(path)}."
        cost=sum(next(w for v,w in WEIGHTED[u] if v==v2) for u,v2 in zip(path,path[1:])) if weighted else None
        steps.append(graph_frame(msg,visited,goal,path=path,cost=cost))
    else:
        steps.append(graph_frame(f"There is no path from {start} to {goal}.",visited))
    return steps


def mst_trace(name):
    # The existing tested implementation determines the MST; frames reveal its edges.
    edges,total=prims(MST_GRAPH,"A") if name=="Prim's MST" else kruskals(MST_GRAPH)
    steps=[graph_frame("We want to connect every node while minimising total edge weight.")]
    chosen=[];running=0
    for edge in edges:
        u,v,w=edge
        chosen.append(edge);running+=w
        steps.append(graph_frame(f"Choose edge {u}—{v} (weight {w}). Running total: {running}.",edges=chosen,cost=running))
    steps.append(graph_frame(f"Minimum spanning tree complete. Total weight: {total}.",edges=chosen,cost=total))
    return steps


def math_trace(name,a,b=None):
    if name=="Euclidean GCD":
        steps=[{"message":f"Find the greatest common divisor of {a} and {b}.","pair":(a,b)}]
        while b:
            remainder=a%b
            steps.append({"message":f"{a} = {b} × {a//b} + {remainder}. Replace ({a}, {b}) with ({b}, {remainder}).","pair":(b,remainder)})
            a,b=b,remainder
        steps.append({"message":f"The remainder is zero. GCD = {abs(a)}.","pair":(a,0)})
        return steps
    limit=a;is_prime=[True]*(limit+1);is_prime[0]=is_prime[1]=False
    steps=[{"message":f"Start with possible primes from 2 to {limit}.","primes":[i for i in range(2,limit+1)]}]
    for p in range(2,math.isqrt(limit)+1):
        if is_prime[p]:
            for x in range(p*p,limit+1,p):is_prime[x]=False
            steps.append({"message":f"{p} is prime. Cross out its multiples, starting at {p*p}.","primes":[i for i in range(2,limit+1) if is_prime[i]],"focus":p})
    primes=[i for i in range(2,limit+1) if is_prime[i]]
    steps.append({"message":f"Done! Found {len(primes)} primes up to {limit}.","primes":primes})
    return steps


def plot_bars(step):
    data=step['data'];n=len(data)
    fig,ax=plt.subplots(figsize=(10,5.3))
    fig.patch.set_facecolor('#142139');ax.set_facecolor('#142139')
    colors=['#22c55e' if i in step['done'] else '#f59e0b' if i in step['active'] else '#3b82f6' for i in range(n)]
    # All bars start at y=0. Their heights equal the actual array values.
    # Matplotlib automatically draws negative numbers below the zero baseline.
    bars=ax.bar(range(n),data,bottom=0,color=colors,width=.67)
    label_offset=max(0.35,(max(data)-min(data)+1)*.06)
    for i,(_,v) in enumerate(zip(bars,data)):
        label_y=v+label_offset if v>=0 else v-label_offset
        ax.text(i,label_y,str(v),color='#e2e8f0',ha='center',
                va='bottom' if v>=0 else 'top',fontsize=17,fontweight='bold')
    ax.axhline(0,color='#94a3b8',linewidth=1,alpha=.5)
    ax.set_xticks(range(n));ax.set_xticklabels([str(i) for i in range(n)],color='#cbd5e1',fontsize=13)
    ax.tick_params(axis='y',colors='#94a3b8');ax.spines[:].set_visible(False)
    ax.set_ylim(min(-1,min(data)-2),max(3,max(data)*1.25+1))
    ax.grid(axis='y',alpha=.1);ax.set_axisbelow(True)
    fig.tight_layout()
    return fig


def plot_graph(step,weighted=False,mst=False):
    graph=MST_GRAPH if mst else WEIGHTED if weighted else GRAPH
    positions=POSITIONS
    fig,ax=plt.subplots(figsize=(10,5.3))
    fig.patch.set_facecolor('#142139');ax.set_facecolor('#142139')
    chosen={frozenset((u,v)) for u,v,*_ in step.get('edges',[])}
    path_edges={frozenset((u,v)) for u,v in zip(step.get('path',[]),step.get('path',[])[1:])}
    used=set()
    for u,adj in graph.items():
        for item in adj:
            v,w=item if isinstance(item,tuple) else (item,None)
            edge=frozenset((u,v))
            if edge in used:continue
            used.add(edge)
            x1,y1=positions[u];x2,y2=positions[v]
            active=edge in chosen or edge in path_edges
            ax.plot([x1,x2],[y1,y2],color='#22c55e' if active else '#50617e',lw=4 if active else 2,zorder=1)
            if w is not None:
                ax.text((x1+x2)/2,(y1+y2)/2+.15,str(w),color='#fbbf24',fontsize=15,ha='center',weight='bold')
    for node,(x,y) in positions.items():
        color='#22c55e' if node in step.get('path',[]) else '#f59e0b' if node==step.get('current') else '#3b82f6' if node in step.get('visited',[]) else '#263e63'
        ax.scatter(x,y,s=1200,c=color,edgecolors='#dbeafe',linewidths=1.5,zorder=2)
        ax.text(x,y,node,color='#fff',fontsize=19,ha='center',va='center',fontweight='bold',zorder=3)
    ax.set_xlim(-.7,3.7);ax.set_ylim(-.8,3.8);ax.set_aspect('equal');ax.axis('off')
    fig.tight_layout()
    return fig


def render_step(category,algorithm,step):
    if category in ('Sorting','Searching'):
        fig=plot_bars(step);st.pyplot(fig,use_container_width=True);plt.close(fig)
        st.caption('Blue = ordinary value  ·  Amber = current operation  ·  Green = completed / found')
    elif category in ('Pathfinding','Graph Algorithms'):
        fig=plot_graph(step,algorithm in ('Dijkstra','A*'),category=='Graph Algorithms')
        st.pyplot(fig,use_container_width=True);plt.close(fig)
        st.caption('Amber = current node  ·  Blue = visited  ·  Green = selected path / spanning-tree edge')
        if step.get('cost') is not None:st.metric('Current cost',step['cost'])
    elif algorithm=='Euclidean GCD':
        a,b=step['pair'];col1,col2=st.columns(2)
        col1.metric('a',a);col2.metric('b',b)
    else:
        primes=step['primes']
        st.markdown('**Numbers that have not been crossed out:**')
        st.write(', '.join(map(str,primes)) if primes else 'None')
        st.metric('Remaining prime candidates',len(primes))


def get_steps(category,algorithm,values,target,start,goal,a,b,n):
    if category=='Sorting':return sorting_trace(algorithm,values)
    if category=='Searching':return searching_trace(algorithm,values,target)
    if category=='Pathfinding':return path_trace(algorithm,start,goal)
    if category=='Graph Algorithms':return mst_trace(algorithm)
    if algorithm=='Euclidean GCD':return math_trace(algorithm,a,b)
    return math_trace(algorithm,n)


# Teaching material uses the *actual* execution frames above, with additional
# reading pauses. No quizzes or external model/API calls are required.
PSEUDOCODE = {
    "Bubble Sort": ["FOR each pass through the array", "    FOR each adjacent pair (j, j+1)", "        IF array[j] > array[j+1]", "            SWAP array[j] and array[j+1]", "RETURN the sorted array"],
    "Selection Sort": ["FOR each position i", "    minimum = i", "    SEARCH the remaining values", "    SWAP minimum into position i", "RETURN the sorted array"],
    "Insertion Sort": ["FOR each value after the first", "    key = current value", "    SHIFT larger previous values right", "    INSERT key into the gap", "RETURN the sorted array"],
    "Merge Sort": ["IF segment has one value: RETURN", "SPLIT the segment into halves", "RECURSIVELY sort each half", "MERGE two sorted halves", "RETURN sorted result"],
    "Quick Sort": ["CHOOSE a pivot", "COMPARE each value with pivot", "MOVE smaller values to the left", "PLACE pivot between partitions", "RECURSE on both partitions"],
    "Heap Sort": ["BUILD a max-heap", "SWAP the largest value to the end", "REDUCE the unsorted heap", "RESTORE max-heap order", "RETURN sorted values"],
    "Linear Search": ["FOR each index i", "    CHECK array[i] against target", "    IF equal: RETURN i", "RETURN -1 if absent"],
    "Binary Search": ["SORT the input array", "SET low=0, high=n-1", "CHECK the middle element", "DISCARD the impossible half", "REPEAT until found or empty"],
    "Jump Search": ["SORT input; choose jump size √n", "JUMP through block boundaries", "FIND the possible block", "SCAN each element in that block", "RETURN index or -1"],
    "BFS": ["PUT start in a FIFO queue", "REMOVE the front node", "IF goal reached: rebuild path", "ENQUEUE each undiscovered neighbour", "REPEAT until queue is empty"],
    "DFS": ["PUT start on a LIFO stack", "POP the top node", "IF goal reached: rebuild path", "PUSH each undiscovered neighbour", "REPEAT until stack is empty"],
    "Dijkstra": ["distance[start] = 0; others = ∞", "POP smallest distance from heap", "RELAX each outgoing weighted edge", "UPDATE distances and parents", "REBUILD shortest path"],
    "A*": ["SET g(start)=0", "CHOOSE smallest f = g + h", "RELAX each neighbour", "UPDATE g, parent and f", "REBUILD path on reaching goal"],
    "Prim's MST": ["START from any vertex", "FIND cheapest edge leaving the tree", "ADD edge and new vertex", "REPEAT until all vertices connected"],
    "Kruskal's MST": ["SORT edges by ascending weight", "EXAMINE the next lightest edge", "ADD it only if it causes no cycle", "STOP after V-1 selected edges"],
    "Euclidean GCD": ["WHILE b is not zero", "    remainder = a MOD b", "    SET a = b; b = remainder", "RETURN absolute value of a"],
    "Sieve of Eratosthenes": ["MARK 2 through n as candidates", "FOR each unmarked prime p ≤ √n", "    CROSS OUT multiples from p²", "RETURN all remaining candidates"],
}

# Concept-stage notes are separate from the working/step narration.
WHY = {
    "Bubble Sort": "Each comparison checks local order. Repeated passes push the largest unsorted value to the end.",
    "Selection Sort": "Once the smallest remaining value is chosen, its final sorted position is fixed.",
    "Insertion Sort": "The left-hand portion stays sorted while we make space for the next value.",
    "Merge Sort": "Splitting makes the problem smaller; merging two sorted halves preserves their order.",
    "Quick Sort": "Partitioning places the pivot between lower and higher groups, reducing the remaining work.",
    "Heap Sort": "A max-heap keeps the greatest remaining value at the root so we can move it to the end.",
    "Linear Search": "Without relying on sorted order, we must check values until we find the target.",
    "Binary Search": "Sorted order lets one comparison eliminate an entire half of the remaining candidates.",
    "Jump Search": "Jumps narrow down a promising block, while a short linear scan locates the exact value.",
    "BFS": "The queue explores nodes in increasing distance (edge count) from the start.",
    "DFS": "A stack follows one discovered branch before coming back to another; the path may not be shortest.",
    "Dijkstra": "With nonnegative edge weights, the least costly unsettled vertex can be expanded safely.",
    "A*": "The priority combines distance already travelled with an estimate to the goal; optimality requires an admissible heuristic.",
    "Prim's MST": "The cheapest edge across the current tree boundary can safely extend a minimum spanning tree.",
    "Kruskal's MST": "Taking low-cost edges without forming cycles gradually builds a minimum spanning tree.",
    "Euclidean GCD": "Replacing (a, b) by (b, a mod b) does not change the set of common divisors.",
    "Sieve of Eratosthenes": "Every composite number has a prime factor, so crossing out prime multiples leaves primes.",
}


def pseudo_line(name, message, index, last):
    """Choose one relevant pseudocode line for each execution frame."""
    if index == 0:
        return 0
    if index == last:
        return len(PSEUDOCODE[name]) - 1
    m = message.lower()
    if name in ("Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort", "Heap Sort"):
        if "compare" in m or "smaller" in m or "minimum" in m: return min(2, len(PSEUDOCODE[name])-1)
        if "swap" in m or "place" in m or "insert" in m or "shift" in m or "copy" in m or "merge" in m: return min(3, len(PSEUDOCODE[name])-1)
        return 1
    if name in ("Linear Search", "Binary Search", "Jump Search"):
        if "discard" in m or "jump" in m: return min(3,len(PSEUDOCODE[name])-1)
        if "check" in m or "scan" in m or "middle" in m: return 2 if name != "Linear Search" else 1
        return 1
    if name in ("BFS", "DFS"):
        if "discover" in m: return 3
        if "visit" in m: return 1
        return 2
    if name in ("Dijkstra", "A*"):
        if "improve" in m: return 3
        if "expand" in m: return 1
        return 2
    if name in ("Prim's MST", "Kruskal's MST"):
        return 2 if "choose" in m else 1
    if name == "Euclidean GCD":
        return 2 if "replace" in m else 1
    return 2 if "cross" in m else 1


def make_lesson(name, category, execution_steps, overview, complexity, space):
    """Wrap recorded algorithm frames in a complete teacher-led lesson."""
    original = list(execution_steps)
    if not original:
        return []

    def paused(base, message, stage, why, code_line=0):
        record = base.copy()
        record.update(message=message, stage=stage, why=why, code_line=code_line)
        return record

    concept = WHY[name]
    intro = paused(original[0], f"Welcome! Today we're learning {name}. {overview}",
                   "1 · Introduction", "First understand the goal; we will look at the actual input before any operations happen.")
    explanation = paused(original[0], f"The key idea: {concept}",
                         "2 · Core concept", "Watch how this principle appears in each operation shown on the right.")
    setup = paused(original[0], original[0]['message'], "3 · Initial setup",
                   "This is our starting state. Follow the coloured highlights as the algorithm changes it.")
    lesson = [intro, explanation, setup]
    last = len(original)-1
    for i, step in enumerate(original[1:], 1):
        line = pseudo_line(name, step['message'], i, last)
        why = concept
        if i == last:
            stage = "5 · Final result"
            why = "The demonstration is complete. Compare the final state with the starting input."
        else:
            stage = "4 · Step-by-step execution"
        lesson.append(paused(step, step['message'], stage, why, line))
    lesson.append(paused(original[-1],
                         f"Time complexity: {complexity}. Space complexity: {space}. "
                         "Review the steps, then try your own input to see how the behaviour changes.",
                         "6 · Complexity and recap",
                         f"Remember: {concept}", len(PSEUDOCODE[name])-1))
    return lesson


def show_pseudocode(name, active_line):
    import html
    lines = PSEUDOCODE[name]
    markup = ['<div class="code-panel">']
    for i, line in enumerate(lines):
        css = 'code-line current' if i == active_line else 'code-line'
        markup.append(f'<div class="{css}"><span style="color:#8494ac;padding-right:12px;">{i+1:02}</span>{html.escape(line).replace(" ", "&nbsp;")}</div>')
    markup.append('</div>')
    st.markdown(''.join(markup), unsafe_allow_html=True)

# ----- Sidebar & lesson setup -----
with st.sidebar:
    st.markdown('## 🎓 AlgoTutor')
    st.caption('Your personal algorithm classroom')
    st.divider()
    category=st.radio('Explore a topic',list(ALGORITHMS),key='category')
    algorithm=st.selectbox('Choose your lesson',list(ALGORITHMS[category]),key='algorithm')
    st.divider()
    st.caption('LESSON OPTIONS')
    speed = st.slider('Seconds per step', min_value=1, max_value=8, value=4, step=1,
                      help='The default is 4 seconds per step so you can read the explanations.')
    st.caption('Manual stepping is the default. Play is optional.')
    if category in ('Sorting','Searching'):
        source=st.radio('Array input',('Sample array','Custom array'),key='source')
        raw='8, 3, 5, 1, 9, 2' if source=='Sample array' else st.text_input('Numbers separated by commas','8, 3, 5, 1, 9, 2')
        try:
            values=[int(x.strip()) for x in raw.split(',')]
            if not 2<=len(values)<=25:raise ValueError('Enter between 2 and 25 integers.')
        except ValueError:
            st.error('Enter 2–25 valid whole numbers, separated by commas.');st.stop()
        target=int(st.number_input('Target value',value=5,step=1)) if category=='Searching' else None
    else:values=[8,3,5,1,9,2];target=None
    start=goal='A'
    if category=='Pathfinding':
        start=st.selectbox('Start node',list(GRAPH))
        goal=st.selectbox('Goal node',list(GRAPH),index=3)
    a=b=0;n=30
    if category=='Mathematical':
        if algorithm=='Euclidean GCD':
            a=int(st.number_input('First integer',min_value=1,value=48,step=1))
            b=int(st.number_input('Second integer',min_value=1,value=18,step=1))
        else:
            n=int(st.number_input('Upper limit',min_value=2,max_value=200,value=30,step=1))
    st.divider()
    st.caption('All 17 original algorithm modules remain separate and unchanged.')

# Stable lesson ID ensures changing inputs resets the playback.
lesson_key=(category,algorithm,tuple(values) if category in ('Sorting','Searching') else (),target,start,goal,a,b,n)
if st.session_state.get('lesson_key')!=lesson_key:
    st.session_state.lesson_key=lesson_key
    raw_steps=get_steps(category,algorithm,values,target,start,goal,a,b,n)
    st.session_state.steps=make_lesson(algorithm,category,raw_steps,*INFO[algorithm])
    st.session_state.step_index=0
    st.session_state.playing=False
    st.session_state.next_advance=time.monotonic()+speed

complexity,space,overview=INFO[algorithm]
st.markdown('<span class="eyebrow">● LIVE CLASSROOM / GUIDED LESSON</span>',unsafe_allow_html=True)
st.title(algorithm)
st.markdown(f'<p class="subtitle">{overview}</p>',unsafe_allow_html=True)
m1,m2,m3=st.columns(3)
m1.metric('Time complexity',complexity)
m2.metric('Space complexity',space)
m3.metric('Lesson steps',len(st.session_state.steps))
st.write('')

# Streamlit reruns this section automatically only for optional Play mode.
# The monotonic clock prevents the old 0.75-second automatic stepping.
@st.fragment(run_every='0.5s')
def player():
    steps=st.session_state.steps
    index=st.session_state.step_index
    now=time.monotonic()
    if st.session_state.playing and now>=st.session_state.next_advance:
        if index<len(steps)-1:
            index+=1
            st.session_state.step_index=index
            st.session_state.next_advance=now+speed
        if index>=len(steps)-1:
            st.session_state.playing=False

    current=steps[st.session_state.step_index]
    st.markdown(f'<span class="lesson-chip">{current["stage"]}</span>',unsafe_allow_html=True)
    left,right=st.columns([1.05,1.65],gap='large')
    with left:
        st.markdown('<div class="eyebrow">👩‍🏫 YOUR VIRTUAL TEACHER</div>',unsafe_allow_html=True)
        st.markdown('<div class="teacher-title">What is happening?</div>',unsafe_allow_html=True)
        import html
        st.markdown(f'<div class="lesson-card"><div class="teacher-body">{html.escape(current["message"])}</div></div>',unsafe_allow_html=True)
        st.markdown('<div class="teacher-title">Why does this matter?</div>',unsafe_allow_html=True)
        st.markdown(f'<div class="lesson-card"><div class="teacher-why">{html.escape(current["why"])}</div></div>',unsafe_allow_html=True)
        if st.session_state.step_index==len(steps)-1:
            st.success('Lesson finished! Replay or choose a different input.')
        else:
            st.caption('Read the explanation, then choose Next. Or select Play for an automatic lesson.')
    with right:
        top_left,top_right=st.columns([3,1])
        top_left.markdown('### Live demonstration')
        top_right.caption(f'Step {index+1} of {len(steps)}')
        render_step(category,algorithm,current)
        st.progress(st.session_state.step_index/max(len(steps)-1,1))
        prev_btn,play_btn,next_btn,reset_btn=st.columns(4)
        if prev_btn.button('◀ Previous',use_container_width=True,disabled=index==0):
            st.session_state.playing=False
            st.session_state.step_index=max(0,index-1)
            st.rerun(scope='fragment')
        if play_btn.button('⏸ Pause' if st.session_state.playing else '▶ Play',type='primary',use_container_width=True,disabled=index==len(steps)-1):
            st.session_state.playing=not st.session_state.playing
            st.session_state.next_advance=time.monotonic()+speed
            st.rerun(scope='fragment')
        if next_btn.button('Next ▶',use_container_width=True,disabled=index==len(steps)-1):
            st.session_state.playing=False
            st.session_state.step_index=min(len(steps)-1,index+1)
            st.rerun(scope='fragment')
        if reset_btn.button('↺ Reset',use_container_width=True):
            st.session_state.playing=False
            st.session_state.step_index=0
            st.rerun(scope='fragment')
        st.markdown('### Understand the code')
        pseudo_tab, python_tab = st.tabs(['🧭 Guided pseudocode', '🐍 Actual Python code'])
        with pseudo_tab:
            st.caption('The highlighted line follows the current lesson step.')
            show_pseudocode(algorithm, current['code_line'])
        with python_tab:
            st.caption('This is the real function from your algorithm module, not a separate example.')
            try:
                function = ALGORITHMS[category][algorithm]
                source_code = textwrap.dedent(inspect.getsource(function))
                st.code(source_code, language='python', line_numbers=True)
            except (OSError, TypeError) as exc:
                st.warning('The Python source is not available in this environment.')



player()
with st.expander('📖 Lesson notes / how this algorithm works'):
    st.write(overview)
    st.write(f'**Time complexity:** {complexity}  |  **Space complexity:** {space}')
    if algorithm in ('Binary Search','Jump Search'):
        st.caption('The returned index refers to the sorted array, not the original input.')
    if algorithm=='DFS':
        st.caption('DFS does not guarantee the shortest path; BFS does for unweighted graphs.')
    if category=='Graph Algorithms':
        st.caption('The demonstration reveals the minimum-spanning-tree edges returned by your tested algorithm.')
