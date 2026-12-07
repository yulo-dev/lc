class Solution:
    def videoStitching(self, clips: list[list[int]], time: int) -> int:
        clips.sort(key = lambda x: (x[0], x[1]))
        res = 0
        curr_end = 0
        max_end = 0
        i = 0

        while curr_end < time:

            #比較所有候選區間
            while i < len(clips) and clips[i][0] <= curr_end:
                max_end = max(max_end, clips[i][1])
                i += 1
            
            if max_end == curr_end:
                return -1

            curr_end = max_end
            res += 1

        return res



    #clips=[[0,2],[4,6],[8,10],[1,9],[1,5],[5,9]]
    #time = 10

    #initial: curr_end = 0, max_end=0, i=0, res=0

    #round1: curr_end=0
    #[0,2] -> max_end=2, i=1
    #[1,5] -> start > curr_end, stop
    #curr_end = 2, res = 1

    #round2: curr_end=2
    #[1,5] -> max_end=5, i=2
    #[1,9] -> max_end=9, i=3
    #[4,6] -> start > curr_end, stop
    #curr_end = 9, res = 2

    #round3: curr_end=9
    #[4,6] -> max_end=9, i=4
    #[5,9] -> max_end=9, i=5
    #[8,10] -> max_end=10, i=6
    #i==len(clips), stop
    #curr_end = 10, res = 3

    #curr_end >= time, exit outer while
    #return 3
