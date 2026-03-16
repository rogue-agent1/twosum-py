#!/usr/bin/env python3
"""Two-sum and k-sum solvers."""
import argparse,json,itertools
def two_sum(nums,target):
    seen={}
    for i,n in enumerate(nums):
        c=target-n
        if c in seen: return [seen[c],i]
        seen[n]=i
    return None
def three_sum(nums,target=0):
    nums.sort(); results=[];n=len(nums)
    for i in range(n-2):
        if i>0 and nums[i]==nums[i-1]: continue
        l,r=i+1,n-1
        while l<r:
            s=nums[i]+nums[l]+nums[r]
            if s==target: results.append([nums[i],nums[l],nums[r]]); l+=1; r-=1
            elif s<target: l+=1
            else: r-=1
    return results
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("two"); a.add_argument("nums"); a.add_argument("-t","--target",type=int,required=True)
    a=sub.add_parser("three"); a.add_argument("nums"); a.add_argument("-t","--target",type=int,default=0)
    args=p.parse_args()
    if args.cmd=="two": nums=json.loads(args.nums); print(two_sum(nums,args.target))
    elif args.cmd=="three": nums=json.loads(args.nums); print(three_sum(nums,args.target))
if __name__=="__main__": main()
