import numpy as np
class RandomSearch:
    """
    Random Search Optimizer
    """

    def __init__(
        self,
        objective_function,
        lower_bound,
        upper_bound,
        dimension,
        max_iterations
    ):
        """
        初始化随机搜索算法

        Parameters
        ----------
        objective_function : function
            目标函数，例如 sphere()

        lower_bound : float
            搜索下界

        upper_bound : float
            搜索上界

        dimension : int
            问题维度

        max_iterations : int
            最大搜索次数
        """

        # 保存目标函数
        self.objective_function = objective_function

        # 保存搜索范围
        self.lower_bound = lower_bound
        self.upper_bound = upper_bound

        # 保存问题维度
        self.dimension = dimension

        # 保存最大迭代次数
        self.max_iterations = max_iterations

    def optimize(self):
        """
        执行随机搜索算法
        """

        best_value = float("inf")
        best_position = None

        for i in range(self.max_iterations):
            x = np.random.uniform(
                self.lower_bound,
                self.upper_bound,
                self.dimension
            )
            value = self.objective_function(x)
            if value < best_value:
                best_value = value
                best_position = x.copy()

        print("================================")
        print("Random Search Finished!")
        print("Best Position:", best_position)
        print("Best Value:", best_value)

        return best_position, best_value