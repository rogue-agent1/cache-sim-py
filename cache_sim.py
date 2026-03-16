class Cache:
    def __init__(s,size,block_size,assoc):
        s.sets=size//(block_size*assoc);s.assoc=assoc;s.block_size=block_size
        s.cache=[[None]*assoc for _ in range(s.sets)];s.lru=[[0]*assoc for _ in range(s.sets)]
        s.hits=s.misses=s.time=0
    def access(s,addr):
        s.time+=1;block=addr//s.block_size;set_idx=block%s.sets;tag=block//s.sets
        for i in range(s.assoc):
            if s.cache[set_idx][i]==tag: s.hits+=1;s.lru[set_idx][i]=s.time;return True
        s.misses+=1;victim=min(range(s.assoc),key=lambda i:s.lru[set_idx][i])
        s.cache[set_idx][victim]=tag;s.lru[set_idx][victim]=s.time;return False
    def hit_rate(s): return s.hits/(s.hits+s.misses) if(s.hits+s.misses) else 0
def demo():
    for assoc,name in[(1,"Direct"),(2,"2-way"),(4,"4-way")]:
        c=Cache(256,16,assoc);addrs=[i*4 for i in range(100)]+[i*4 for i in range(50)]
        for a in addrs: c.access(a)
        print(f"{name:8s}: hits={c.hits}, misses={c.misses}, rate={c.hit_rate():.1%}")
if __name__=="__main__": demo()
