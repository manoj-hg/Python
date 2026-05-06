MAX,MIN=1000,-1000
def minimax(depth,nodeIndex,maximizing_Player,values,alpha,beta,branching,maxdepth):
    if depth==maxdepth:
        return values[nodeIndex]
    if maximizing_Player:
            best=MIN
            for i in range(0,branching):
                 val=minimax(depth+1,nodeIndex*branching+i,False,values,alpha,beta,branching,maxdepth)
                 best=max(best,val)
                 alpha=max(alpha,best)
                 if alpha>=beta:
                      break 
            return best
            
    else:
         best=MAX
         for i in range(0,branching):
              val=minimax(depth+1,nodeIndex*branching+i,True,values,alpha,beta,branching,maxdepth)
              best=min(best,val)
              beta=min(beta,best)
              if beta<=alpha:
                   break
         return best
         
b=2
maxdepth=3
values=[3,5,6,9,1,2,0,-1]
print("The optimal value is : ",minimax(0,0,True,values,MIN,MAX,b,maxdepth))

b=4
maxdepth=2
values=[3,5,6,9,1,2,0,-1,-3,-5,-6,-9,-1,-2,0,1]
print("The optimal value is :",minimax(0,0,True,values,MIN,MAX,b,maxdepth))