import math

B = [' '] * 9
H, A = 'X', 'O'
W = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def show(): print('\n' + '\n'.join(f"| {B[i]} | {B[i+1]} | {B[i+2]} |" for i in range(0,9,3)) + '\n')
def win(p): return any(all(B[i]==p for i in c) for c in W)
def moves(): return [i for i,v in enumerate(B) if v==' ']
def minimax(d, a, b, max_): 
    if win(A): return 10 - d
    if win(H): return d - 10
    if not moves(): return 0
    best = -math.inf if max_ else math.inf
    for i in moves():
        B[i] = A if max_ else H
        val = minimax(d+1, a, b, not max_)
        B[i] = ' '
        if max_:
            best = max(best, val)
            a = max(a, best)
        else:
            best = min(best, val)
            b = min(b, best)
        if b <= a: break
    return best

def ai(): 
    best, move = -math.inf, -1
    for i in moves():
        B[i] = A
        score = minimax(0, -math.inf, math.inf, False)
        B[i] = ' '
        if score > best: best, move = score, i
    B[move] = A

def human(): 
    while True:
        try:
            m = int(input("Your move (1-9): ")) - 1
            if 0 <= m < 9 and B[m] == ' ':
                B[m] = H
                break
        except: pass
        print("Invalid move.")

print("🎮 You are X, AI is O.")
show()
while True:
    human(); show()
    if win(H): print("🎉 You win!"); break
    if not moves(): print("🤝 Draw!"); break
    print("💻 AI is thinking...")
    ai(); show()
    if win(A): print("💻 AI wins!"); break
    if not moves(): print("🤝 Draw!"); break