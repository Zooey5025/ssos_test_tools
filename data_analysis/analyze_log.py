import pandas as pd
import matplotlib.pyplot as plt

# 出力用のリスト
data = {
    'time': [],  # 経過時間（秒）
    'delta_dot_target_1': [],
    'delta_dot_target_2': [],
    'delta_dot_target_3': [],
    'delta_dot_target_4': [],
    'delta_dot_motor_1': [],
    'delta_dot_motor_2': [],
    'delta_dot_motor_3': [],
    'delta_dot_motor_4': [],
    'delta_1': [],
    'delta_2': [],
    'delta_3': [],
    'delta_4': [],
    'tau_inp_1': [],
    'tau_inp_2': [],
    'tau_inp_3': []
}

# 一時保存用
temp = {}
initial_time = None  # 初回のUNIX timeを保存

# ファイル読み込み
with open('log.txt', 'r') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        if 'UNIX time' in line:
            unix_time_ms = int(line.split(':')[1].strip())
            if initial_time is None:
                initial_time = unix_time_ms
            elapsed_time = (unix_time_ms - initial_time) / 1000.0  # 秒に変換
            temp['time'] = elapsed_time

        elif 'tau_inp:' in line:
            values = list(map(float, line.split(':')[1].split()))
            temp['tau_inp'] = values

        elif 'delta_dot_target' in line:
            values = list(map(float, line.split(':')[1].split()))
            temp['delta_dot_target'] = values

        elif 'delta_dot_motor' in line:
            values = list(map(float, line.split(':')[1].split()))
            temp['delta_dot_motor'] = values

        elif 'delta:' in line:
            values = list(map(float, line.split(':')[1].split()))
            temp['delta'] = values

            # すべて揃ったら保存
            if all(k in temp for k in ['time', 'tau_inp', 'delta_dot_target', 'delta_dot_motor', 'delta']):
                data['time'].append(temp['time'])

                for i in range(4):
                    data[f'delta_dot_target_{i+1}'].append(temp['delta_dot_target'][i])
                    data[f'delta_dot_motor_{i+1}'].append(temp['delta_dot_motor'][i])
                    data[f'delta_{i+1}'].append(temp['delta'][i])
                for i in range(3):
                    data[f'tau_inp_{i+1}'].append(temp['tau_inp'][i])

                temp.clear()

# DataFrame に変換
df = pd.DataFrame(data)
df.to_csv('log_out.csv', index=False)
print(df)

# グラフ描画：target vs motor
def plot_target_vs_motor(df):
    plt.figure(figsize=(12, 8))
    for i in range(1, 5):
        plt.plot(df['time'].to_numpy(), df[f'delta_dot_target_{i}'].to_numpy(),
                 label=f'target_{i}', linestyle='-', marker='o')
        plt.plot(df['time'].to_numpy(), df[f'delta_dot_motor_{i}'].to_numpy(),
                 label=f'motor_{i}', linestyle='--', marker='x')
    plt.title('Delta Dot Target vs Motor (1–4)')
    plt.xlabel('Elapsed Time [s]')
    plt.ylabel('Value')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('target_vs_motor.png')
    plt.show()

# グラフ描画：delta
def plot_series(df, base_name, title):
    plt.figure(figsize=(10, 6))
    for i in range(1, 5):
        plt.plot(df['time'].to_numpy(), df[f'{base_name}_{i}'].to_numpy(), label=f'{base_name}_{i}')
    plt.title(title)
    plt.xlabel('Elapsed Time [s]')
    plt.ylabel('Value')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(f'{base_name}.png')
    plt.show()

# グラフ描画：tau_inp
def plot_tau_inp(df):
    plt.figure(figsize=(10, 6))
    for i in range(1, 4):
        plt.plot(df['time'].to_numpy(), df[f'tau_inp_{i}'].to_numpy(), label=f'tau_inp_{i}')
    plt.title('Tau Input (1–3)')
    plt.xlabel('Elapsed Time [s]')
    plt.ylabel('Torque [Nm]')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('tau_inp.png')
    plt.show()

# 描画実行
plot_target_vs_motor(df)
plot_series(df, 'delta', 'Delta (1–4)')
plot_tau_inp(df)
