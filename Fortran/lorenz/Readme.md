# Lorenz Attractor (Fortran 2018 + RK4)

## 编译与运行
    make            # 编译
    make run        # 积分并输出轨迹数据
    make plot       # 弹窗显示（数据不存在时自动先算）
    make plot-save  # 弹窗 + 保存 lorenz.png
    make debug      # 带边界检查的调试版
    make clean

## 文件
    mod_lorenz.f90   参数类型、RHS、RK4、解析诊断
    main.f90         双轨迹积分（初值差 1e-6）
    scripts/plot.py  4 子图可视化

## 参数
默认 sigma=10, rho=28, beta=8/3（经典混沌参数）
步长 h=1e-3，总时长 t=200，每 10 步输出一帧

## 依赖
    sudo apt install -y gfortran python3-numpy python3-matplotlib python3-tk

## 物理

1963 年，MIT 气象学家 Edward N. Lorenz 在研究二维热对流时，简化天气预报模型，发现了确定性系统中的不可预测性，即 "蝴蝶效应" 的数学原型。
$$
\begin{aligned}\frac{dx}{dt} &= \sigma\,(y - x)\\\frac{dy}{dt} &= x\,(\rho - z) - y\\\frac{dz}{dt} &= x\,y - \beta\,z\end{aligned}
$$

三个变量的物理含义，x 表示对流翻滚的强度，y 表示上升流与下降流之间的温差，z 表示垂直温度剖面对线性分布的偏离；

三个参数的含义，σ 是黏性/热扩散比，ρ 是加热强度，β 是几何纵横比因子。

### 数值方法

选择四阶 Runge-Kutta 算法 (RK4)，

- 定步长 + 等间隔输出，便于直接画图、做 FFT、算包络；
- 局部误差 $O(h^5)$，全局 $O(h^4)$。$h=10^{-12}$ s 时单步误差 $\sim10^{-24}$，完全可忽略；
- 每步 4 次 RHS 求值，OBE 的 RHS 只有约 15 次浮点运算，开销极小；
- 3 维系统，RK4 的 4 个中间状态用固定长度数组，无动态分配。