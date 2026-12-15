ab,ac,bc=input().split()
if ab=='<' and bc=='<' and ac=='<':
    print('B')
elif ab=='<' and ac=='<' and bc=='>':
    print('C')
elif ab=='<' and ac=='>' and bc=='<':
    print('B')
elif ab=='<' and ac=='>' and bc=='>':
    print('A')
elif ab=='>' and ac=='>' and bc=='>':
    print('B')
elif ab=='>' and ac=='>' and bc=='<':
    print('C')
elif ab=='>' and ac=='<' and bc=='>':
    print('A')
elif ab=='>' and ac=='<' and bc=='<':
    print('A')
