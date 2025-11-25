<script>
    // 配置MathJax数学公式渲染
    window.MathJax = {
        tex: {
            inlineMath: [['$', '$'], ['\\(', '\\)']],
            displayMath: [['$$', '$$'], ['\\[', '\\]']],
            processEscapes: true
        },
        options: {
            enableMenu: false,
            menuOptions: {
                settings: {
                    texHints: true,
                    semantics: false,
                    zoom: 'NoZoom',
                    zscale: '200%'
                }
            }
        },
        chtml: {
            displayAlign: 'left',
            displayIndent: '0',
            scale: 1,
            minScale: 0.5,
            maxScale: 2
        }
    };

    // 主题管理模块
    const ThemeManager = {
        currentTheme: 'light',
        
        init: function() {
            // 检测系统主题偏好
            if (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) {
                this.currentTheme = 'dark';
            }
            this.apply(this.currentTheme);
            
            // 监听系统主题变化
            window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', e => {
                if (!this.currentTheme) {
                    this.apply(e.matches ? 'dark' : 'light');
                }
            });
        },
        
        apply: function(theme) {
            this.currentTheme = theme;
            const themeIcon = document.getElementById('themeIcon');
            const themeText = document.getElementById('themeText');
            
            if (theme === 'dark') {
                document.documentElement.setAttribute('data-theme', 'dark');
                themeIcon.textContent = '☀☀️';
                themeText.textContent = '浅色模式';
            } else {
                document.documentElement.removeAttribute('data-theme');
                themeIcon.textContent = '🌙🌙';
                themeText.textContent = '深色模式';
            }
            
            // 重新绘制画布（如果已初始化）
            if (typeof AnimationManager.redrawCanvases === 'function') {
                AnimationManager.redrawCanvases();
            }
        },
        
        toggle: function() {
            const newTheme = this.currentTheme === 'light' ? 'dark' : 'light';
            this.apply(newTheme);
        }
    };

    // 导航控制模块
    const NavigationController = {
        showSection: function(sectionId) {
            // 隐藏所有章节
            document.querySelectorAll('.section').forEach(section => {
                section.classList.remove('active');
            });
            
            // 显示目标章节
            document.getElementById(sectionId).classList.add('active');
            
            // 更新导航按钮状态
            document.querySelectorAll('nav button').forEach(button => {
                button.classList.remove('active');
            });
            event.target.classList.add('active');
            
            // 重新渲染数学公式
            if (window.MathJax) {
                window.MathJax.typeset();
            }

            // 如果是动画章节，初始化动画
            if (sectionId === 'animation') {
                AnimationManager.initAnimations();
            }
        }
    };

    // 动画管理模块
    const AnimationManager = {
        domainAnimationId: null,
        rangeAnimationId: null,
        
        initAnimations: function() {
            this.initDomainAnimation();
            this.initRangeAnimation();
        },
        
        redrawCanvases: function() {
            if (document.getElementById('domainCanvas')?.getContext) {
                this.initDomainAnimation();
            }
            if (document.getElementById('rangeCanvas')?.getContext) {
                this.initRangeAnimation();
            }
        },
        
        initDomainAnimation: function() {
            const canvas = document.getElementById('domainCanvas');
            if (!canvas) return;
            
            const ctx = canvas.getContext('2d');
            canvas.width = canvas.offsetWidth;
            canvas.height = canvas.offsetHeight;

            const width = canvas.width;
            const height = canvas.height;
            const margin = 40;
            const graphWidth = width - 2 * margin;
            const graphHeight = height - 2 * margin;
            const colors = getThemeColors();

            function drawAxes() {
                ctx.clearRect(0, 0, width, height);
                ctx.fillStyle = colors.background;
                ctx.fillRect(0, 0, width, height);
                
                // 绘制坐标轴代码...
                // 省略详细绘制代码，保持示例简洁
            }

            function drawDomain(progress) {
                drawAxes();
                
                // 绘制定义域外的区域
                ctx.fillStyle = 'rgba(255, 0, 0, 0.1)';
                ctx.fillRect(margin, margin, graphWidth / 2 - 20, graphHeight);
                ctx.fillRect(margin + graphWidth / 2 + 20, margin, graphWidth / 2 - 20, graphHeight);
                
                // 绘制函数曲线
                ctx.beginPath();
                ctx.strokeStyle = colors.primary;
                ctx.lineWidth = 3;
                
                // 详细绘制代码...
                
                if (progress > 0.5) {
                    ctx.fillStyle = colors.text;
                    ctx.font = '14px Arial';
                    ctx.textAlign = 'center';
                    ctx.fillText('定义域: (-∞, -1) ∪ (1, +∞)', width / 2, margin - 10);
                }
            }

            // 动画控制函数
            let domainStartTime = null;
            const animateDomain = (timestamp) => {
                if (!domainStartTime) domainStartTime = timestamp;
                const elapsed = timestamp - domainStartTime;
                const progress = Math.min(elapsed / 2000, 1);
                drawDomain(progress);
                if (progress < 1) {
                    this.domainAnimationId = requestAnimationFrame(animateDomain);
                }
            };

            // 暴露控制方法
            window.startDomainAnimation = () => {
                if (this.domainAnimationId) {
                    cancelAnimationFrame(this.domainAnimationId);
                }
                domainStartTime = null;
                this.domainAnimationId = requestAnimationFrame(animateDomain);
            };

            window.resetDomainAnimation = () => {
                if (this.domainAnimationId) {
                    cancelAnimationFrame(this.domainAnimationId);
                    this.domainAnimationId = null;
                }
                drawAxes();
            };

            drawAxes();
        },
        
        initRangeAnimation: function() {
            // 类似于initDomainAnimation的实现
            // 省略详细代码...
        }
    };

    // 练习系统模块
    const ExerciseSystem = {
        data: {
            totalScore: 0,
            questionScores: { '1': 0, '2': 0, '3': 0, '4': 0 },
            maxScores: { '1': 25, '2': 25, '3': 25, '4': 25 },
            correctAnswers: { '1': 'A', '2': 'A', '3': 'A', '4': 'C' }
        },
        
        checkAnswer: function(questionId) {
            const selectedOption = document.querySelector(`input[name="q${questionId}"]:checked`);
            if (!selectedOption) {
                this.showFeedback(`q${questionId}-feedback`, 'incorrect', '请选择一个答案！');
                return;
            }
            
            const userAnswer = selectedOption.value;
            const correctAnswer = this.data.correctAnswers[questionId];
            
            if (userAnswer === correctAnswer) {
                this.data.questionScores[questionId] = this.data.maxScores[questionId];
                const feedbackText = this.getCorrectFeedback(questionId);
                this.showFeedback(`q${questionId}-feedback`, 'correct', feedbackText);
                this.updateQuestionScore(`q${questionId}-score`, 'correct', '25分');
                this.markAnswerOptions(questionId, correctAnswer);
                
                // 显示额外提示
                if (questionId === '2') {
                    document.getElementById('q2-hint').style.display = 'block';
                } else if (questionId === '4') {
                    document.getElementById('q4-steps').style.display = 'block';
                }
            } else {
                this.data.questionScores[questionId] = 0;
                const feedbackText = this.getIncorrectFeedback(questionId);
                this.showFeedback(`q${questionId}-feedback`, 'incorrect', feedbackText);
                this.updateQuestionScore(`q${questionId}-score`, 'incorrect', '0分');
                this.markAnswerOptions(questionId, correctAnswer);
            }
            
            this.updateTotalScore();
        },
        
        getCorrectFeedback: function(questionId) {
            const feedbacks = {
                '1': '✅ 正确！定义域需要同时满足：1) 根号内非负：x+2≥0 ⇒ x≥-2；2) 分母不为零：x²-1≠0 ⇒ x≠±1',
                '2': '✅ 正确！解不等式 x²-3x+2>0 ⇒ (x-1)(x-2)>0 ⇒ x∈(-∞,1)∪(2,+∞)',
                '3': '✅ 正确！使用判别式法：设y=2x/(x²+1)，整理得yx²-2x+y=0，判别式Δ=4-4y²≥0 ⇒ y∈[-1,1]',
                '4': '✅ 正确！定义域为[0,4]，在x=0和x=4时f(x)=2，在x=2时f(x)=2√2≈2.828，是最小值和最大值'
            };
            return feedbacks[questionId];
        },
        
        getIncorrectFeedback: function(questionId) {
            const feedbacks = {
                '1': '❌❌ 答案错误。正确答案是 A。注意x=-2在定义域内，因为根号内可以等于零',
                '2': '❌❌ 答案错误。正确答案是 A。解不等式(x-1)(x-2)>0，解集是x<1或x>2',
                '3': '❌❌ 答案错误。正确答案是 A。使用判别式法或观察函数的最大最小值',
                '4': '❌❌ 答案错误。正确答案是 C。计算端点值和极值点的函数值进行比较'
            };
            return feedbacks[questionId];
        },
        
        showFeedback: function(elementId, type, message) {
            const feedbackElement = document.getElementById(elementId);
            feedbackElement.className = `feedback ${type} show`;
            feedbackElement.innerHTML = message;
            
            if (message.includes('\\(') || message.includes('\\[')) {
                if (typeof MathJax !== 'undefined') {
                    MathJax.typesetPromise([feedbackElement]).catch(console.error);
                }
            }
        },
        
        updateQuestionScore: function(elementId, type, score) {
            const scoreElement = document.getElementById(elementId);
            scoreElement.className = `question-score ${type}`;
            scoreElement.textContent = score;
        },
        
        markAnswerOptions: function(questionId, correctAnswer) {
            document.querySelectorAll(`input[name="q${questionId}"]`).forEach(radio => {
                const label = radio.closest('label');
                if (radio.value === correctAnswer) {
                    label.classList.add('correct');
                } else if (radio.checked) {
                    label.classList.add('incorrect');
                }
            });
        },
        
        updateTotalScore: function() {
            const total = Object.values(this.data.questionScores).reduce((sum, score) => sum + score, 0);
            this.data.totalScore = total;
            
            document.getElementById('totalScore').textContent = Math.round(total);
            
            const progressFill = document.getElementById('progressFill');
            progressFill.style.width = `${total}%`;
            
            // 根据分数设置进度条颜色
            progressFill.style.background = total >= 90 ? 
                'linear-gradient(90deg, #28a745, #20c997)' :
                total >= 70 ? 
                'linear-gradient(90deg, #ffc107, #fd7e14)' :
                'linear-gradient(90deg, var(--button-border), var(--primary-gradient-end))';
        },
        
        resetAllAnswers: function() {
            Object.keys(this.data.questionScores).forEach(key => {
                this.data.questionScores[key] = 0;
            });
            
            document.querySelectorAll('input[type="radio"]').forEach(radio => {
                radio.checked = false;
            });
            
            document.querySelectorAll('.feedback').forEach(feedback => {
                feedback.className = 'feedback';
                feedback.innerHTML = '';
            });
            
            document.querySelectorAll('.question-score').forEach(score => {
                score.className = 'question-score';
                score.textContent = '未答题';
            });
            
            document.querySelectorAll('.answer-options label').forEach(label => {
                label.classList.remove('correct', 'incorrect');
            });
            
            document.getElementById('q2-hint').style.display = 'none';
            document.getElementById('q4-steps').style.display = 'none';
            
            this.updateTotalScore();
        },
        
        showAllHints: function() {
            document.getElementById('q2-hint').style.display = 'block';
            document.getElementById('q4-steps').style.display = 'block';
            
            const hintMessages = {
                'q1-feedback': '💡💡 提示：定义域需要同时满足：1) 根号内非负：x+2≥0 ⇒ x≥-2；2) 分母不为零：x²-1≠0 ⇒ x≠±1',
                'q2-feedback': '💡💡 提示：解不等式x²-3x+2>0，先因式分解(x-1)(x-2)>0，然后画数轴分析',
                'q3-feedback': '💡💡 提示：使用判别式法：设y=2x/(x²+1)，整理成关于x的二次方程，要求判别式Δ≥0',
                'q4-feedback': '💡💡 提示：计算端点值f(0)=2，f(4)=2+0=2，极值点f(2)=√2+√2=2√2≈2.828'
            };
            
            Object.entries(hintMessages).forEach(([id, message]) => {
                const element = document.getElementById(id);
                if (!element.classList.contains('show')) {
                    this.showFeedback(id, 'partial', message);
                }
            });
        }
    };

    // 辅助函数
    function getThemeColors() {
        const isDark = ThemeManager.currentTheme === 'dark';
        return {
            axes: isDark ? '#e0e0e0' : '#333',
            primary: isDark ? '#8b9ef3' : '#667eea',
            secondary: isDark ? '#ff8b8b' : '#ff6b6b',
            fill: isDark ? 'rgba(139, 158, 243, 0.3)' : 'rgba(102, 126, 234, 0.3)',
            background: isDark ? '#2a2a3e' : 'white',
            text: isDark ? '#e0e0e0' : '#333'
        };
    }

    // 初始化
    document.addEventListener('DOMContentLoaded', function() {
        ThemeManager.init();
        
        // 绑定事件
        window.toggleTheme = ThemeManager.toggle.bind(ThemeManager);
        window.showSection = NavigationController.showSection.bind(NavigationController);
        window.checkAnswer = ExerciseSystem.checkAnswer.bind(ExerciseSystem);
        window.resetAllAnswers = ExerciseSystem.resetAllAnswers.bind(ExerciseSystem);
        window.showAllHints = ExerciseSystem.showAllHints.bind(ExerciseSystem);
        
        // 初始化练习系统
        ExerciseSystem.updateTotalScore();
        
        // 初始化MathJax
        if (typeof MathJax !== 'undefined') {
            MathJax.typesetPromise().then(() => {
                console.log('MathJax公式渲染完成');
            });
        }
    });
</script>