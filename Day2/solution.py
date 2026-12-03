const_str = 'roygbv'

with open ('input.txt','r') as file:
    items = [line.strip() for line in file]
    items=list(items[0])



def distance(items, const_str):
    pos = {char:i for i, char in enumerate(const_str)}
    cnt=0
    #Starting pos is always 'r'
    for i in range(len(items)):
        curr_char = items[i]
        if i!=0: # for all cases outside of items[0] or starting pos
            last_char = items[i-1]
            if curr_char == last_char: #if last pos is the same as curr pos, a full rotation of 6
                cnt+= 6
            else:
                distance = (pos[curr_char]-pos[last_char])%6 #distance traveled from last char to curr char mod 6 to loop around the key string 'roygbv'
                cnt+=distance
            #print(cnt)
        elif curr_char=='r': #if starting pos = r edge case
            cnt+=6
            #print("starting count{}".format(cnt))
        else: # else starting pos is mapped distance from r
            cnt+= pos[curr_char] 
            #print(cnt)
    return cnt

def rearrange(items):
    #gather all the char based on pos hierarchy and group them. E.g. R prio 1, v prio 2, -> b,g,y,o  chars next to eachother than equal are 6 dist so we want to create as many of these cases as possible
    #starting with r
    r=[]
    v=[]
    b=[]
    g=[]
    y=[]
    o=[]
    for i in items:
        if i=='r':
            r.append(i)
        if i == 'v':
            v.append(i)
        if i=='b':
            b.append(i)
        if i == 'g':
            g.append(i)
        if i == 'y':
            y.append(i)
        if i == 'o':
            o.append(i)
    return(r+v+b+g+y+o)
   
        
print(distance(items, const_str)) #solution to Part 1
print(distance(rearrange(items), const_str)) #solution to Part 2




