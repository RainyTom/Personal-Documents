## DAG-AWARE VECTOR SEARCH
我们的数据集是具有目录层级特征的向量数据集，PE-ONLINE是使用倒排索引存储每个目录的直属文件ID组合而成的bitmap，而PE-OFFLINE是使用倒排索引存储每个目录及其子目录的文件ID组合而成的bitmap，前者倾向于非递归查询的效率，后者倾向于递归搜索的效率，二者都是用一个统一的ANN索引来做位图上的谓词过滤搜索。TrieHI是引入前缀树对目录结构进行存储，每个节点存直属以及子节点的bitmap，使用相同的ANN索引来做谓词过滤搜索，这样有利于DSM操作，效率上递归搜索TrieHI和PE-OFFLINE持平，非递归搜索和PE-OFFLINE持平。

>[!Note]
> 现有OPENVIKING实并未用到ANN索引，内置CAGRA 图索引


## 隐私保护轨迹搜索
Recall-u/I 不要求最高，所有的都放在80以上
Precision-u/I
query time-d
密文大小-u
查询负载-u，v（平均轨迹点个数）
补一个实验数据集


