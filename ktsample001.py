#
#@(#) kt sample 001 python code
#
#Software Enginner kfalcon
#
#
class ktsample:

 def mprint(self):
  print("sample01")
 # return()

 def method_call(self,val):
  mval={'mp':self.mprint}
  mval[val]()

if __name__=='__main__':
 import sys   
 kts=ktsample()
 val=sys.argv[1]
 #print(val)
 kts.method_call(val)   