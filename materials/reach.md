# Reach 과제 평가표

[SHAPE 로봇 학습 실습 · SO-101](../README.md)

![격자 바닥 위 노란 SO-101 로봇팔의 Reach 시뮬레이션 장면](../artifacts/education_reach_200k_20261105_191839/reach-preview.png)

## 학습 곡선 읽기

왼쪽 그래프의 세로축은 시뮬레이션 성공률이고, 오른쪽은 평균 리턴입니다. 가로축의 같은 학습 시점을 골라 두 그래프의 값을 읽으세요.

[![학습 시점별 시뮬레이션 성공률과 평균 리턴](../artifacts/education_reach_200k_20261105_191839/learning-curve.png)](../artifacts/education_reach_200k_20261105_191839/learning-curve.png)

| 과제 | 시뮬레이션 평가값 |
|---|---|
| 150,000스텝에서 두 지표 읽기 | 성공률 90% · 평균 리턴 63.22 |
| 175,000스텝에서 두 지표 읽기 | 성공률 85% · 평균 리턴 131.88 |
| 두 시점의 변화 비교하기 | 성공률은 5%p 낮아졌고 평균 리턴은 높아졌습니다. |

## CSV에서 성공률 읽기

[CSV](../artifacts/education_reach_200k_20261105_191839/learning-curve.csv)의 `timesteps`가 학습 시점입니다. `eval_success_rate`는 성공률, `eval_mean_return`은 평균 리턴입니다. README가 있는 폴더에서 다음 명령을 실행해 두 평가 시점의 성공률을 표와 비교해 보세요.

```sh
python scripts/check_reach.py
```

[CSV 확인 코드](../scripts/check_reach.py)
