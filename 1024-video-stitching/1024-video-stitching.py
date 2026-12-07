class Solution:
    def videoStitching(self, clips: list[list[int]], time: int) -> int:
        clips.sort(key = lambda x: (x[0], x[1]))
        res = 0
        curr_end = 0
        max_end = 0
        i = 0

        while curr_end < time:

            #比較所有候選區間
            #候選區間來自比較他的start time 能夠比前一組的end time 早 或是等於, 代表可以無縫接軌前一組 就可以納入候選人清單, 再從清單中選一個最晚結束的
            while i < len(clips) and clips[i][0] <= curr_end:
                max_end = max(max_end, clips[i][1])
                i += 1
            
            #這邊卡很久: 比較完這一組候選區間後, 如果最遠能到的位置仍然等於目前的位置, 代表沒有任何候選可以讓覆蓋範圍繼續延伸
            if max_end == curr_end:
                return -1

            #line13的while loop: 我們要固定同一輪的候選範圍，而不是一邊比較、一邊擴大候選範圍
            #所以不會在那個while loop內取代curr_end
            curr_end = max_end
            res += 1

        return res



    #clips=[[0,2],[4,6],[8,10],[1,9],[1,5],[5,9]]
    #clips=[[0,2],[1,5],[1,9],[4,6],[8,10],[5,9]]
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
