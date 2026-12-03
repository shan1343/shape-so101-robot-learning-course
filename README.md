# SHAPE 로봇 학습 실습 · SO-101

서울대 로봇 동아리 SHAPE의 2026년 2학기 Physical AI 교육에서 쓴 하드웨어 실습 자료입니다. 교육생들은 SO-101 로봇팔을 직접 조립한 뒤, 시뮬레이션에서 강화학습으로 팔을 목표 지점까지 움직이게 하고 그 정책을 실제 로봇팔에서 돌려 봅니다. 마지막에는 사람이 조종한 시범을 모아 로봇이 그 동작을 따라 하도록 모방학습을 합니다.

<table>
<tr>
<td width="50%"><img src="images/reach-8-goals.gif" alt="시뮬레이션에서 학습한 Reach 정책이 목표점 8개를 차례로 찾아가는 장면" width="370"></td>
<td width="50%"><img src="images/cup-pick-teleop.gif" alt="실물 SO-101 손목 카메라에 찍힌 원격조작 컵 집기 장면" width="370"></td>
</tr>
<tr>
<td><sub>시뮬레이션에서 학습한 Reach 정책이 목표점 8개를 차례로 찾아가는 장면 (2배속)</sub></td>
<td><sub>실물 SO-101을 원격조작해 컵 집기 시범 데이터를 모으는 장면 (손목 카메라, 출처 <a href="https://huggingface.co/datasets/SNU-SHAPE/study.26-2">SNU-SHAPE/study.26-2</a>)</sub></td>
</tr>
</table>

**[공동 시연 데이터 (Hugging Face)](https://huggingface.co/datasets/SNU-SHAPE/study.26-2)** · **[Reach 과제 자료](materials/reach.md)** · **[학습 곡선 읽기 코드](scripts/check_reach.py)**

## 조교로 맡은 일

저는 하드웨어 실습 조교로, 강화학습 실습을 중심으로 맡았습니다.

**강화학습.** 로봇팔이 목표 지점에 닿는 Reach 과제를 직접 PPO로 학습시키고, 그 정책과 평가 영상을 수업 자료로 만들었습니다. 수업에서는 교육생들과 상태·행동·보상을 정하는 방법과 학습 곡선 읽는 법을 함께 연습했습니다. 물리 조건을 바꿨을 때 정책이 흔들리는 이유와, 시뮬레이션에서 학습한 정책을 실제 로봇팔로 옮길 때 살펴볼 점도 같이 다뤘습니다.

**모방학습.** 원격조작으로 컵 집기 시범을 모으는 실습을 진행했습니다. 모은 영상과 관절 기록이 서로 맞는지 확인하고, ACT와 확산 정책으로 학습시킨 뒤 부족한 시범을 다시 보충하는 과정을 함께했습니다.

**하드웨어.** 로봇팔 조립과 모터 보정 실습을 준비하고, 조별로 막히는 부분을 같이 풀었습니다. Windows와 WSL에서 로봇팔 USB가 잡히지 않는 것처럼 실습 때마다 생기던 문제는 해결 순서를 정리해 두었습니다.

## 과정 흐름

| 주차 | 내용 |
| --- | --- |
| 1–2주 | 개발 환경, 좌표계와 기구학, 로봇팔 조립·배선·보정 |
| 3–4주 | 신경망과 영상 인식, 언어 모델 기초 |
| 5–6주 | 강화학습: 상태·행동·보상, PPO, 시뮬레이션과 실제 로봇의 차이 |
| 7–8주 | 모방학습: 원격조작 시범 수집, 행동 복제, ACT와 확산 정책 |
| 9–10주 | 언어 지시로 움직이는 로봇 모델, 팀 최종 프로젝트 발표 |

## 수업 장면

<table>
<tr>
<td width="50%"><img src="images/05-assembly.png" alt="SO-101 조립"></td>
<td width="50%"><img src="images/06-motor-id.png" alt="모터 ID와 관절"></td>
</tr>
<tr>
<td><sub>로봇팔 관절과 그리퍼를 조립하는 모습</sub></td>
<td><sub>조립할 때 보는 모터 ID와 관절 위치 자료</sub></td>
</tr>
<tr>
<td><img src="images/01-isaaclab-scene.png" alt="Isaac Lab Reach 환경"></td>
<td><img src="images/02-reach-rollout.png" alt="Reach 정책 재생"></td>
</tr>
<tr>
<td><sub>시뮬레이터에 올린 SO-101과 Reach 과제 환경</sub></td>
<td><sub>학습한 정책이 빨간 점까지 팔을 움직이는 장면</sub></td>
</tr>
<tr>
<td colspan="2"><img src="images/04-demonstration-gripper.png" alt="시범 수집" width="60%"></td>
</tr>
<tr>
<td colspan="2"><sub>원격조작으로 컵 집기 시범을 모을 때 손목 카메라에 찍힌 장면. 이 시범으로 모방학습 정책을 학습합니다.</sub></td>
</tr>
</table>

## 직접 돌려 보기

```sh
git clone https://github.com/shan1343/shape-so101-robot-learning-course.git
cd shape-so101-robot-learning-course
python scripts/check_reach.py
```

Reach 학습 기록에서 수업 때 함께 읽은 두 평가 시점의 성공률을 출력합니다. 추가 패키지는 필요하지 않습니다.

## 실습 전 확인할 것

- 다른 로봇의 보정 파일을 복사해 쓰지 않습니다.
- 토큰을 파일이나 로그에 남기지 않습니다.
- 시범을 모을 때는 조마다 다른 세션 이름을 씁니다.

## 자료 출처

공동 시연 데이터는 SHAPE 교육팀이 Hugging Face에 공개한 [study.26-2](https://huggingface.co/datasets/SNU-SHAPE/study.26-2)에 있습니다. 문서 구성은 [Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero)(MIT)를 참고했습니다.