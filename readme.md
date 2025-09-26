安装miniconda

    wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh


    chmod +x Miniconda3-latest-Linux-x86_64.sh


    ./Miniconda3-latest-Linux-x86_64.sh

    按提示操作，包括同意许可协议、选择安装路径等,重启命令行工具。

    conda --version

    添加清华源（可选）：对于国内用户，为了加速包下载，可以添加清华源
    conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main/
    conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/free/
    conda config --set show_channel_urls yes



安装miniconda：

    conda create -n myflaskapp python=3.12

    conda activate myflaskapp

    conda install flask numpy matplotlib scikit-learn

    conda list
    
pip install flask scipy numpy


docker部署：

    在项目根目录下运行以下命令构建 Docker 镜像：


    docker build -t my-test-app:v1.0 -f Dockerfile .


    将构建好的镜像保存为 .tar 文件：
    docker save my-test-app:v1.0 > my-test-app-1.0.tar

    docker load -i /path/to/destination/my-test-app-1.0.tar

    docker run  -d  --name=mytestapp  -v $(pwd)/logs:/app/logs \-p5001:5001 my-test-app:v1.0 
    访问
    curl -X POST http://localhost:5001/getUserList


    curl -X GET http://localhost:5001/getUserInfo?accounts=加密串
处理跨域
pip install flask-cors