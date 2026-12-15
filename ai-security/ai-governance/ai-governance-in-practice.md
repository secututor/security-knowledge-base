# AI Governance in Practice

> 약어: AI=Artificial Intelligence, NIST=미국 국립표준기술연구소, ISO=국제표준화기구, IEC=국제전기기술위원회, EU=유럽연합, LLM=Large Language Model, RAG=Retrieval-Augmented Generation, KPI=Key Performance Indicator

이 문서는 앞의 아홉 문서(01~09)에서 다룬 AI 거버넌스·위험 관리(Risk Management)를 **실제 조직에서 어떻게 운영하고, 교육하고, 점검하고, 발견사항(Findings)을 정리하는지** 정리한 연결 지도다. 새로운 표준 사실보다 앞 문서들을 잇는 데 중점을 둔다. 일반 거버넌스·위험·컴플라이언스의 실무 적용은 [GRC in Practice](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md)에 있다. 개요 지도는 [AI Governance & Risk](README.md)에 있다.

## 1. 개요 (What)

AI 거버넌스는 문서를 갖추는 것으로 끝나지 않는다. 정책이 있어도 **실제 사용 사례가 목록에 올라오고, 등급에 따라 승인되고, 사람이 감독하고, 변경 때 재평가되고, 교육받은 사람이 쓰는지**가 운영의 핵심이다. 그 운영이 돌아가는지 **정기적으로 확인하고 고치는 순환**이 있어야 거버넌스가 살아 있다.

비유하면 **안전 관리 체계의 운영**이다. 안전 규정이 있어도 현장 점검, 교육, 사고 보고, 개선이 없으면 규정은 서랍 속 문서로 남는다.

**질문에서 문서로 찾아가기**

| 질문 | 먼저 볼 문서 |
|------|------------|
| 우리 조직의 AI 사용 현황과 책임자는 누구인가? | [AI Governance Fundamentals](ai-governance-fundamentals.md) |
| 위험을 어떤 틀로 관리할까? | [NIST AI Risk Management Framework](nist-ai-rmf.md) |
| 관리체계로 운영·인증받으려면? | [*ISO/IEC 42001* AI Management System](iso-iec-42001-ai-management-system.md) |
| 어떤 법이 우리에게 적용되는가? | [AI Regulation Landscape](ai-regulation-landscape.md) |
| 이 사용 사례는 얼마나 위험하고 영향은 어떤가? | [AI Risk & Impact Assessment](ai-risk-impact-assessment.md) |
| 공정성·설명·고지는 어떻게 다루는가? | [Responsible AI: Fairness & Transparency](responsible-ai-fairness-transparency.md) |
| 사람은 어디서 감독하고 무엇을 기록하는가? | [Human Oversight, Accountability & Audit](human-oversight-accountability-audit.md) |
| 학습 데이터(Training Data)·개인정보·저작권은? | [AI Data, Privacy & IP Governance](ai-data-privacy-ip-governance.md) |
| 외부 AI를 도입·계약할 때는? | [AI Third-Party & Supply Chain Governance](ai-third-party-supply-chain-governance.md) |
| 운영은 어떻게 하고 교육·지표·점검은 어떻게 하는가? | 이 문서 3절 |

이 문서는 법률 자문을 대신하지 않는다. 법의 적용 여부와 세부 요건은 해당 관할의 현행 법령으로 확인한다.

## 2. 배경 / 원리 (Why & How)

### 2.1 운영 순환

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "18px", "primaryColor": "#e8eef7", "primaryTextColor": "#1f2328", "primaryBorderColor": "#7a8ca8", "secondaryColor": "#eef1f5", "tertiaryColor": "#f5f7fa", "lineColor": "#8a8a8a", "edgeLabelBackground": "#eef1f5", "clusterBkg": "#f5f7fa", "clusterBorder": "#7a8ca8", "actorBkg": "#e8eef7", "actorBorder": "#7a8ca8", "actorTextColor": "#1f2328", "actorLineColor": "#8a8a8a", "signalColor": "#8a8a8a", "signalTextColor": "#8a8a8a", "noteBkgColor": "#fff8dc", "noteTextColor": "#1f2328", "noteBorderColor": "#c9b458"}, "flowchart": {"nodeSpacing": 25, "rankSpacing": 30, "padding": 8}, "sequence": {"width": 110, "height": 40, "boxMargin": 6, "noteMargin": 6, "actorMargin": 40}}}%%
flowchart LR
    A["기반<br>정책·역할·목록"] --> B["운영<br>승인·감독·교육"]
    B --> C["측정<br>지표·모니터링"]
    C --> D["점검<br>감사·시험"]
    D --> E["시정·개선<br>정책 갱신"]
    E --> A
```

텍스트 설명: 정책·역할·사용 사례 목록으로 기반을 세우고, 사용 승인·감독·교육으로 운영한다. 지표와 모니터링으로 측정하고, 감사·시험으로 점검하며, 발견사항을 시정해 정책과 운영에 반영한다. 이 순환은 이 지식베이스가 정리한 **개념 모델**이며 표준이 정한 고정 단계가 아니다.

### 2.2 작게 시작하기

처음부터 모든 것을 갖출 필요는 없다. 아래는 규모가 작거나 AI를 막 쓰기 시작한 조직이 우선순위를 정할 때 참고하는 **설명용 시작점**이며 표준이 정한 최소 요건이 아니다.

| 순서 | 먼저 할 일 | 관련 문서 |
|:---:|-----------|---------|
| 1 | 쓰고 있는 AI 파악(사용 사례 목록)과 책임자 지정 | [01](ai-governance-fundamentals.md) |
| 2 | 데이터 라벨별 AI 사용 허용 기준과 금지 사항 정책 | [01](ai-governance-fundamentals.md), [08](ai-data-privacy-ip-governance.md) |
| 3 | 사용 사례 1차 위험 분류와 승인 경로 | [05](ai-risk-impact-assessment.md) |
| 4 | 외부 AI 도입 경로 통제(구매·계약 확인) | [09](ai-third-party-supply-chain-governance.md) |
| 5 | 중요 사용 사례의 사람 감독과 중지 권한 | [07](human-oversight-accountability-audit.md) |
| 6 | 사용자 교육과 신고 경로 | 이 문서 3.2 |
| 7 | 법적 적용 여부 검토 | [04](ai-regulation-landscape.md) |
| 8 | 점검과 개선 순환 | 이 문서 3.4 |

- 규모가 커지면 관리체계 표준(03)과 정식 프로그램으로 확장한다. 법적 적용 대상인 조직은 순서와 무관하게 해당 법의 요구를 먼저 확인한다.

## 3. 상세 (Details)

### 3.1 정책 운영

정책의 내용은 [AI Governance Fundamentals 3.1 정책·표준·절차](ai-governance-fundamentals.md#31-정책표준절차)에 있다. 운영에서 중요한 것은 정책이 **업무 흐름 안에서 실제로 작동**하는지다.

| 단계 | 하는 일 | 산출물 | 담당(예) |
|------|--------|--------|---------|
| 요청 | 새 AI 사용·변경 요청 | 요청서(용도·데이터·사용자) | 요청 부서 |
| 1차 분류 | 위험 등급 분류, 법적 적용 검토 필요 여부 | 등급, 필요한 검토 목록 | AI 거버넌스 담당 |
| 검토 | 보안·개인정보·법무·공급자 실사(Due Diligence) | 검토 의견, 위험 등록부(Risk Register) | 각 전문 부서 |
| 승인 | 등급별 승인자가 조건부 승인 | 승인 기록(조건·기한) | 위험 소유자(Risk Owner) |
| 등록 | 사용 사례 목록에 기록 | 목록 항목(감독 모델·재평가 계기) | 담당자 |
| 운영·모니터링 | 감독, 지표, 이상 보고 | 로그, 지표 | 운영 조직 |
| 변경·종료 | 변경 시 재평가, 종료 시 정리 | 변경·종료 기록 | 담당자 |

- 이 표는 **설명용 흐름**이며 조직마다 다르다. 등급이 낮은 사용 사례는 짧은 경로로, 높은 사용 사례는 위원회 검토를 거치는 식으로 **경로를 둘 이상** 둔다 → [AI Risk & Impact Assessment 3.6 등급과 통제의 연결](ai-risk-impact-assessment.md#36-등급과-통제의-연결).
- **정책을 기술 통제로 집행**한다. 허용된 AI 서비스 목록, 데이터 유출 통제, 접근 통제(Access Control), 승인 없는 서비스 탐지로 정책이 문서에만 있지 않게 한다. 기술 통제 없이 정책 문서만 있으면 그림자 AI(Shadow AI)가 늘어난다 → [AI Governance Fundamentals 3.4 그림자 AI](ai-governance-fundamentals.md#34-그림자-ai).
- **예외는 기한과 보완 통제(Compensating Control)를 붙여 기록**한다 → [Human Oversight, Accountability & Audit 3.3 개입·승인·중지 권한](human-oversight-accountability-audit.md#33-개입승인중지-권한).
- **쉬운 길을 만든다.** 승인 경로가 너무 느리거나 복잡하면 사람들은 우회한다. 승인된 도구를 제공하고 저위험 사용 사례의 경로를 짧게 하는 것이 정책 준수율을 높인다.

### 3.2 교육과 역량

교육 프로그램의 일반 구조는 [Security Awareness & Training](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md)에 있다. AI에서는 역할별로 필요한 지식이 다르다.

**역할별 교육 내용 예**

| 대상 | 교육 내용 |
|------|---------|
| 모든 사용자 | 승인된 AI 사용 방법, 입력해서는 안 되는 데이터, 출력의 오류 가능성과 검증 책임, 신고 방법 |
| 감독자·검토자 | AI의 한계, 자동화 편향(Automation Bias), 개입·거부·중지 방법, 기록 방법 → [Human Oversight, Accountability & Audit 3.2 실효성 있는 감독의 조건](human-oversight-accountability-audit.md#32-실효성-있는-감독의-조건) |
| AI 개발·운영자 | 보안 위협과 통제, 평가·문서화, 변경 관리(Change Management), 데이터 권리 → [AI Security Assessment](../ai-security-assessment/README.md), [LLM Security](../llm-security/README.md) |
| 조달·법무·개인정보 담당 | 공급자 실사, 계약 조항, 법적 적용, 개인정보·지식재산 → 08, 09 |
| 경영진·위험 소유자 | 위험 등급과 수용 책임, 법적 책임 구조, 사고 때 의사결정 |
| 내부 감사(Internal Audit) | AI 감사 확인 대상, 증거, 독립성 → 07 |

**역량 평가와 격차 분석(Gap Analysis)**

| 방법 | 설명 |
|------|------|
| 역할별 필요 역량 정의 | 역할마다 알아야 할 것과 할 수 있어야 할 것을 정함 |
| 현재 수준 파악 | 설문·시나리오 질문·실습 점검·업무 표본 검토 |
| 격차 도출 | 필요 역량과 현재 수준의 차이로 교육 우선순위 결정 |
| 시나리오 훈련 | 승인 화면 속임수, 입력 금지 데이터, 사고 보고 같은 현실적 상황 연습 |

- 자격증 보유가 역량의 충분조건이나 법적 요건은 아니다. 필요하면 참고 자료로 쓰되, **업무에서 실제로 해당 판단을 내릴 수 있는지**를 점검한다.
- 법이 AI 관련 역량 교육을 요구하는 경우(예: EU AI Act의 AI 리터러시 관련 규정은 제공자(Provider)와 배포자(Deployer)가 직원과 조직을 대신해 AI를 운영·사용하는 사람의 AI 리터러시 개발을 지원하는 조치를 하도록 하며, 대상자의 지식·경험·교육, 사용 맥락, 영향받는 사람을 고려하게 한다. 개정된 규정은 개별 직원에게 특정 수준을 보장하라고 요구하지는 않는 것으로 안내되며 적용 시점과 감독·집행 시점은 구분된다)는 요구의 대상·내용을 공식 원문으로 확인한다. *NIST SP 800-50 Rev. 1*은 AI 리터러시 전용 표준이 아니며 이런 법적 의무를 대체하지 않는다 → [AI Regulation Landscape](ai-regulation-landscape.md).

### 3.3 효과 측정

지표는 **거버넌스가 작동하는지 보여 주는 신호**다. 숫자를 맞추는 것이 목표가 아니다. 아래는 이 지식베이스의 예시이며 표준이 정한 지표가 아니다.

| 영역 | 지표 예 | 유형 | 읽을 때 주의 |
|------|--------|:---:|-----------|
| 가시성 | 사용 사례 목록 등록 수, 발견된 미등록(그림자) AI 수 | 활동·통제 효과 | 발견 수가 늘어난 것이 악화가 아니라 탐지 능력 개선일 수 있음 |
| 승인 | 승인 전 도입된 건수, 승인 소요 시간, 예외 수·만료 건수 | 통제 효과·활동 | 승인 소요 시간이 지나치게 길면 비공식 도입 경로를 택할 위험이 커질 수 있으므로 승인 전 도입·미등록 사용 사례를 함께 본다 |
| 교육 | 역할별 이수율, 평가 결과, 시나리오 훈련 성과 | 활동·품질 | 이수율이 행동 변화를 뜻하지 않음 |
| 감독 | 개입·거부·수정 건수, 사후 표본 오류율 | 활동·품질 | 승인율이 지속적으로 100%에 가깝고 검토 시간이 비정상적으로 짧거나 거부·수정 사례가 없고 독립적 검토 증거도 부족하면 감독이 형식적으로 운영되는지 추가로 점검한다. 승인율만으로는 판정하지 않는다 |
| 위험 | 등급별 사용 사례 수, 열린 위험 항목 수, 기한 초과 항목 | 활동·통제 효과 | 항목 수만으로 관리 수준을 판단하지 않고 심각도·노출 범위·잔여 위험(Residual Risk)·발생 가능성(Likelihood)·처리 기한·처리 효과·반복 원인을 함께 평가 |
| 변경 | 재평가 적시 수행률, 공급자 변경 감지 건수 | 통제 효과 | 감지 건수 0은 변경이 없었다는 뜻일 수도, 감지 경로가 없다는 뜻일 수도 있음 |
| 사고 | 신고 건수, 탐지에서 보고·대응까지 시간 | 결과·통제 효과 | 신고가 적은 것이 안전을 뜻하지 않음 |
| 감사 | 발견사항 종결률, 반복 발견사항 수 | 활동·결과 | 동일·유사 발견사항이 반복되면 기존 시정 조치의 효과 부족이나 통제 설계·실행·책임 배분의 근본 원인(Root Cause)이 남아 있을 가능성을 검토한다(설계 결함의 확정 증거는 아님) |

- **지표 하나로 문화를 판단하지 않는다.** 사고를 신고한 사람을 처벌하면 신고가 줄고 위험은 숨는다. **위험을 알아차리고 알리는 것이 안전한 문화**인지 설문·면담·사례로 함께 본다.
- 지표는 **활동 지표**(교육 이수율, 검토 수행 건수, 공급자 평가 완료율), **통제 효과 지표**(미승인 AI 사용 발견, 변경 통지 누락, 위험 조치 완료), **결과 지표**(AI 관련 사고, 부적절한 출력), **품질 지표**(정확도·편향·안전성 평가)로 나눠 읽는다. 활동 지표가 100%여도 역량이 충분하거나 위험이 제거되었다는 뜻이 아니다. *NIST AI RMF*의 Measure는 측정 결과와 위험의 의미를 평가하는 기능이며 특정 지표 수치로 통제 효과를 자동 판정하지 않는다.
- 품질 지표는 평가 대상, 표본 구성, 평가 기준, 기간, 분모를 정의해야 한다. "오류율 2%"만으로는 어떤 오류를 어떤 모집단에서 쟀는지 알 수 없다. 위 유형 열은 하나의 지표가 여러 성격을 가질 수 있어 주된 성격을 표시한 것이다.
- 지표는 정의(분자·분모·기간)를 고정해야 시간에 따라 비교할 수 있다. 목표치를 정하면 지표를 맞추는 행동이 생길 수 있으므로 지표와 실제 통제 효과를 함께 확인한다.

### 3.4 점검 절차

점검은 거버넌스가 서류가 아니라 **현실에서 작동하는지** 확인하는 활동이다. 일반 감사 절차는 [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)에 있다.

| 단계 | 하는 일 | 확인할 것 |
|------|--------|---------|
| 1. 범위 | 점검 대상 사용 사례·부서·기간 결정 | 등급이 높은 사용 사례 우선, 표본 기준 |
| 2. 자료 요청 | 정책, 목록, 위험 등록부, 승인·변경 기록, 계약, 교육 기록 | 최신 버전인지 |
| 3. 문서 검토 | 요구와 문서 대조(법·표준·내부 정책) | 요구 누락, 근거 없는 주장 |
| 4. 재수행(Re-performance)·표본 | 표본 사용 사례를 골라 승인·평가·감독 기록을 처음부터 추적 | 문서와 실제 일치 |
| 5. 시험 확인 | 중지·롤백·입력 제한 같은 통제를 실제로 시험 | 문서에만 있는지 |
| 6. 면담 | 담당자·감독자·사용자 면담 | 절차를 아는지, 우회 사례 |
| 7. 정리·보고 | 발견사항 작성, 우선순위, 시정 계획 | 근거·영향·원인 구분 |
| 8. 후속 | 시정 확인, 반복 여부 | 닫힌 항목의 재확인 |

- **점검 대상은 위험 등급과 법적 적용으로 고른다.** 모든 사용 사례를 같은 깊이로 보지 않는다.
- 거버넌스 점검과 기술 보안 시험은 서로 보완한다. 기술 시험은 [AI Security Assessment](../ai-security-assessment/README.md)에서, 이 절은 통제 체계가 작동하는지를 본다.
- 점검 결과는 **조건과 한계와 함께** 기록한다(점검 범위, 표본, 시점).

### 3.5 발견사항 정리 예

아래는 설명용 가상 예다. 각 항목은 **기준 → 관찰 사실(Condition) → 잠재 영향(Effect) → 원인(가설) → 권고 → 담당·기한** 구조로 쓰며, 확인된 사실과 영향·원인의 가설을 구분해 표시한다.

| 기준 | 관찰 사실 | 잠재 영향 | 원인(가설, 추가 확인 필요) | 권고 | 관련 문서 |
|------|---------|---------|------------------|------|---------|
| 내부 정책: AI 사용은 사용 사례 목록에 등록 | 네트워크 로그에서 외부 모델 API 호출이 확인되었으나 조사한 목록에서 해당 서비스·사용 사례를 확인하지 못함. 호출 주체·사용 부서·고객 대면 여부는 추가 확인 필요 | 목록에서 누락된 사용 사례라면 등급 분류·영향 평가(Impact Assessment)·승인 절차가 적용되지 않았을 가능성 | SaaS 기능 활성화가 사용 사례 등록·변경 통지 절차와 연결되지 않았을 가능성 | 사실관계 확인 후 목록 등록·등급 분류, SaaS 기능 변경 통지 수신자 지정 | [01](ai-governance-fundamentals.md), [05](ai-risk-impact-assessment.md), [09](ai-third-party-supply-chain-governance.md) |
| 내부 정책: 승인자는 실행될 행동과 근거를 확인할 수 있어야 함 | 승인 화면이 에이전트가 생성한 요약 중심이고 원본 요청·핵심 근거는 표시되지 않음(승인 UI 점검) | 요약의 누락·왜곡이나 조작된 입력으로 승인자가 부정확하게 판단할 위험(실제 조작 사례는 확인되지 않음) | 승인 설계 때 보안 검토가 빠졌을 가능성 | 실행될 행동과 원본 근거 표시, 중요 항목 대조 | [07](human-oversight-accountability-audit.md) |
| 계약: 통지 대상 변경은 사전 통지, 내부 정책: 변경 시 재평가 | 계약에 변경 통지 조항이 있으나 통지 수신자가 지정되어 있지 않고, 확인한 기간의 변경 통지 기록과 최근 버전 변경에 대한 재평가 기록을 찾지 못함(해당 변경이 통지 대상인지는 추가 확인 필요) | 변경 사항을 사전에 평가·검증하지 못했을 가능성 | 담당자 이전 때 수신자·연락 경로가 갱신되지 않았을 가능성 | 수신자 지정, 기준 시험 정기 실행, 통지 대상 변경 정의 확인 | [05](ai-risk-impact-assessment.md), [09](ai-third-party-supply-chain-governance.md) |
| 내부 정책: 학습 데이터는 출처와 이용 근거를 기록 | 검토한 출처 기록 표본 3건 중 1건에서 사용 권한·라이선스 근거를 확인하지 못함. 실제 이용 권한 여부와 나머지 데이터의 상태는 표본만으로 판단할 수 없음 | 권리 문제가 생길 때 영향받는 모델을 파악하기 어려울 가능성 | 학습 투입 전 출처·권리 확인 게이트가 없을 가능성 | 해당 건의 추가 증빙 확인, 출처 기록 필수화, 투입 전 승인 게이트 | [08](ai-data-privacy-ip-governance.md) |
| 내부 정책: 감독자의 개입·검토를 기록 | 검토한 기록에서 표본 기간의 개입·검토 내역을 확인하지 못했고 사후 표본에서 오류가 확인됨. 개입할 상황이 없었는지, 기록 절차가 없는지, 별도 시스템에 기록이 있는지는 추가 확인 필요 | 감독 활동의 수행과 효과를 입증하기 어렵고 감독이 형식화되었을 가능성 | 감독자에게 정보·시간이 부족하거나 기록 기준이 없을 가능성 | 실제 감독 활동·기록 기준 확인, 감독 설계 점검, 개입률 지표 도입 | [07](human-oversight-accountability-audit.md) |

- 발견사항에는 **기준과 관찰 사실을 먼저** 적고 영향과 원인은 가능성·가설로 밝힌다. 표본에서 얻은 사실을 전체의 결론으로 확대하지 않는다("증빙이 없다"는 "권한이 없다"와 다르므로 "검토한 증거에서 확인하지 못함"으로 쓴다). 로그의 호출 흔적만으로 고객 대면 사용을, 통지를 받지 못했다는 사실만으로 공급자의 의무 위반을 단정하지 않는다.
- 권고에는 **통제 설계의 원인**(역할, 절차, 도구)을 다루는 것과 **개별 사건 시정**을 구분해 담는다. 같은 발견이 반복되면 설계 문제다.
- 보고서 양식과 위험 우선순위는 [AI Assessment Report](../ai-security-assessment/ai-assessment-report.md)를 참고한다.

### 3.6 환경별 적용

| 환경·사례 | 특히 볼 점 | 핵심 문서 |
|----------|----------|---------|
| 사내 생성형 AI(Generative AI) 도구 도입 | 입력 금지 데이터, 그림자 AI, 교육, 외부 서비스 조건, 적용 관할의 개인정보·AI 법과 국외 이전(Cross-border Transfer) | [01](ai-governance-fundamentals.md), [04](ai-regulation-landscape.md), [08](ai-data-privacy-ip-governance.md), [09](ai-third-party-supply-chain-governance.md) |
| 고객 대면 챗봇·도우미 | 고지(AI와 상호작용 중임을 알리는 법적 요구와 예외, 생성형 AI·합성 콘텐츠 표시 요구는 관할마다 다름), 오정보·환각(Hallucination) 통제, 사람 에스컬레이션, 설명(모든 챗봇에 같은 설명 의무가 있는 것은 아님), 편향 | [04](ai-regulation-landscape.md), [06](responsible-ai-fairness-transparency.md), [07](human-oversight-accountability-audit.md) → [Misinformation](../llm-security/misinformation.md) |
| 에이전트·자동화 | 도구 권한, 승인 화면, 중지 권한, 기록. 외부 도구·API 공급자와 연동하면 공급자 관리 포함 | [07](human-oversight-accountability-audit.md), [09](ai-third-party-supply-chain-governance.md)(외부 연동 시) → [Excessive Agency](../llm-security/excessive-agency.md) |
| 검색 증강(RAG) 구성 | 참조 데이터 권리·접근 통제, 변경 감지. 외부 벡터 저장소·데이터 공급자를 쓰면 09, 개인정보·저작권 문제가 있으면 04. RAG 자체가 별도의 법적 고위험 유형은 아니며 목적과 데이터로 판단 | [08](ai-data-privacy-ip-governance.md) → [Vector & Embedding Weaknesses](../llm-security/vector-embedding-weaknesses.md) |
| 외부 AI API 연동 | 데이터 이용·학습 재사용 조건, 보존·삭제, 하위 처리자, 처리 위치와 국외 이전, 변경·사고 통지, 종료 계획. 공급자 통제와 우리 조직의 사용·출력 통제를 분리 | [04](ai-regulation-landscape.md), [08](ai-data-privacy-ip-governance.md), [09](ai-third-party-supply-chain-governance.md) |
| 클라우드 관리형 AI 서비스 | 공동 책임(Shared Responsibility) 분담(서비스 유형·계약에 따라 다름), 로그·위치, 키 관리(Key Management), 학습 재사용 조건, 확인 책임, 개인정보·국외 이전 | [04](ai-regulation-landscape.md), [08](ai-data-privacy-ip-governance.md), [09](ai-third-party-supply-chain-governance.md) → [Cloud Security](../../cloud-security/README.md) |
| 통신망 AI(5G·O-RAN 등) | 장비·소프트웨어 공급자의 AI 구성요소, 모델 무결성(Integrity), 모델 배포·롤백과 운영자 변경 승인, 통신 관련 규제. AI를 쓴다는 사실만으로 법적 고위험이 되는 것은 아니며 중요 디지털 인프라(Critical Digital Infrastructure)의 안전 구성요소(Safety Component) 여부 등 법정 요건을 확인 | [02](nist-ai-rmf.md), [04](ai-regulation-landscape.md)(법적 적용 확인), [07](human-oversight-accountability-audit.md), [09](ai-third-party-supply-chain-governance.md) → [Telecom AI Security](../telecom-ai-security/README.md) |
| 규제 대상 용도(채용·신용·의료 등) | 법적 분류(분야만으로 자동 고위험이 되는 것은 아니며 용도·예외·제품 규제 여부 확인), 영향 평가(기본권 영향 평가(Fundamental Rights Impact Assessment)는 법이 정한 배포자·용도에만 적용), 공정성·투명성, 사람의 감독, 개인정보, 기록. 내부 등급이 법정 분류를 대체하지 않음 | [04](ai-regulation-landscape.md), [05](ai-risk-impact-assessment.md), [06](responsible-ai-fairness-transparency.md), [07](human-oversight-accountability-audit.md), [08](ai-data-privacy-ip-governance.md) |
| 외부 모델·구성요소를 고위험 AI 시스템(High-risk AI System)에 통합 | (1) 구성요소 공급자와 시스템 제공자 사이의 정보·기술 접근·지원을 정한 서면 계약(자유·오픈소스 라이선스 제공자에 대한 예외가 있으나 범용 AI 모델(General-Purpose AI Model)은 제외), (2) 범용 AI 모델 제공자의 다운스트림 정보 제공 의무. 두 규율은 서로 다름 | [04](ai-regulation-landscape.md), [09](ai-third-party-supply-chain-governance.md) |
| 개인정보를 처리하는 AI | 컨트롤러·프로세서 지위, 위탁 계약, 영향 평가(모든 개인정보 AI 사용이 자동으로 대상은 아니며 처리의 성격·범위·위험으로 판단), 목적 제한(Purpose Limitation) | [04](ai-regulation-landscape.md), [05](ai-risk-impact-assessment.md)(영향 평가 시), [08](ai-data-privacy-ip-governance.md), [09](ai-third-party-supply-chain-governance.md) |

## 4. 보안 관점 (Security Relevance)

| 실수 | 결과 | 대응 |
|------|------|------|
| 정책은 있으나 기술 통제로 집행하지 않음 | 그림자 AI 확산, 정책 무시 | 허용 목록(Allowlist)·유출 통제·탐지 연결 |
| 승인 경로가 느리고 복잡함 | 우회 확산 | 등급별 경로 분리, 승인된 도구 제공 |
| 교육 이수율로 효과 판단 | 행동은 그대로 | 시나리오 훈련·사후 표본으로 효과 확인 |
| 신고자에게 불이익 | 사고·위험 은폐 | 비난 없는 신고 문화(Blameless Reporting Culture), 신고 경로 |
| 모든 사용 사례를 같은 깊이로 점검 | 고위험 사용 사례 점검 부족 | 등급·법적 적용 기반 표본 |
| 점검을 서류 검토로만 수행 | 문서와 현실 불일치 방치 | 재수행·시험·면담 병행 |
| 발견사항을 개별 사건으로만 시정 | 같은 문제 반복 | 설계 원인 분석, 반복 지표 |
| 지표를 목표치에만 맞춤 | 숫자는 좋아도 통제는 약함 | 지표 정의 고정, 실제 통제 효과 병행 확인 |
| 거버넌스를 보안·법무·개발이 따로 운영 | 책임 공백, 중복 | 역할표와 단일 목록·위험 등록부 |

**어디에 쓰이는가**

- 관리체계 인증 준비: 내부 감사·경영 검토(Management Review) 증거 → [*ISO/IEC 42001* AI Management System](iso-iec-42001-ai-management-system.md).
- 규제 대응: 법적 분류별 의무와 증거 관리 → [AI Regulation Landscape](ai-regulation-landscape.md).
- 기술 점검과 결합: 위험 등급별 시험 계획 → [AI Security Assessment](../ai-security-assessment/README.md).
- 일반 GRC 통합: 전사 위험·감사 순환에 AI 항목을 더함 → [GRC in Practice](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md).

## 5. 심화 (Advanced)

> 보안 컨설턴트·점검자를 위한 세부다. 본문만으로 개념 이해에는 충분하다.

### 5.1 문서별 핵심 점검 질문

| 문서 | 핵심 점검 질문 |
|------|-------------|
| [01 Fundamentals](ai-governance-fundamentals.md) | 사용 사례 목록이 완전하고(그림자 AI 포함) 담당자·등급·감독 모델이 기록되는가? AI 정책이 기존 정책과 연결되는가? |
| 02 NIST AI RMF | 위험 관리 활동(Govern·Map·Measure·Manage)이 기존 위험 관리와 통합되어 있고, 프레임워크를 인증 기준처럼 표현하지 않는가? |
| 03 *ISO/IEC 42001* | 관리체계의 범위·정책·내부 감사·경영 검토가 운영되는가? 인증을 모델 안전의 보증으로 표현하지 않는가? |
| [04 Regulation](ai-regulation-landscape.md) | 관할·적용 대상·의무 주체를 사용 사례별로 판단했는가? 계약상 분담과 법적 역할을 구분하는가? |
| [05 Risk & Impact](ai-risk-impact-assessment.md) | 평가가 사용 사례 단위인가? 법정 분류와 내부 등급이 구분되고 재평가 계기가 변경 관리와 연결되는가? |
| [06 Fairness & Transparency](responsible-ai-fairness-transparency.md) | 집단별 결과와 지표 선택 근거가 기록되는가? 설명·문서·고지가 대상별로 제공되고 한계가 명시되는가? |
| [07 Oversight & Audit](human-oversight-accountability-audit.md) | 감독 모델·권한이 사전 지정되고 개입률이 측정되는가? 감사가 AI 고유 대상을 포함하고 독립적인가? |
| [08 Data, Privacy & IP](ai-data-privacy-ip-governance.md) | 데이터 라벨이 AI 사용 규칙에 연결되고 출처·권리가 기록되는가? 파생물까지 보존·삭제 정책의 대상인가? |
| [09 Third-Party](ai-third-party-supply-chain-governance.md) | 실사 깊이가 등급에 연결되는가? 계약에 데이터 이용·변경 통지·감사·종료가 있고 책임표가 공유되는가? |

### 5.2 AI 사용 정책 목차 예

| 항목 | 담을 내용 |
|------|---------|
| 목적·범위 | 적용 대상(조직·시스템·사람), 정의 |
| 원칙 | 조직이 채택한 Responsible AI 원칙과 사용 사례 등급별 요구 수준 |
| 역할·책임 | 위험 소유자, 승인자, 감독자, 중지 권한자 |
| 사용 승인 | 요청·분류·검토·승인 절차, 예외 |
| 데이터 | 라벨별 AI 사용 허용, 금지 데이터, 외부 서비스 사용 조건 |
| 외부 AI | 구매·계약·실사 요구 |
| 감독·기록 | 감독 모델, 기록 항목, 보존 |
| 교육 | 역할별 교육 요구 |
| 사고·신고 | 신고 방법, 중지 절차 |
| 위반·예외 | 위반 처리, 예외 승인 |
| 검토 | 정책 검토 주기, 변경 이력 |

- 위 목차는 이 지식베이스의 예시이며 표준이 정한 서식이 아니다.

### 5.3 기준 자료

| 자료 | 이 문서와의 관계 |
|------|-----------------|
| *NIST AI RMF 1.0* | 기능 순환, 사회기술적(Socio-technical) 위험, 조직 문화·교육 관련 활동 |
| *ISO/IEC 42001* | 관리체계의 지원(역량·인식·문서화), 운영, 성과 평가(Performance Evaluation), 개선 구조. 앞 단계의 조직 상황(Context of the Organization)·리더십·기획과 함께 연결(명칭·역할만 인용) |
| *ISO/IEC 5338* | AI 시스템 수명주기 프로세스(Life Cycle Processes). 특정 개발 방법론이나 단일 단계 순서를 강제하지 않음(명칭·역할만 인용) |
| *NIST SP 800-50 Rev. 1* | 사이버보안·개인정보 학습 프로그램(Cybersecurity and Privacy Learning Program)의 일반 구조(수명주기 접근). AI 리터러시 전용 표준이 아님 |
| EU AI Act, 「인공지능 발전과 신뢰 기반 조성 등에 관한 기본법」 | 법적 적용 대상 조직의 의무 구조(조항 번호는 원문 확인) |

## 관련 문서

- 상위: [AI Governance & Risk](README.md)
- 이전: [AI Third-Party & Supply Chain Governance](ai-third-party-supply-chain-governance.md)
- 일반 GRC: [GRC in Practice](../../security-fundamentals/governance-risk-compliance/grc-in-practice.md), [Security Awareness & Training](../../security-fundamentals/governance-risk-compliance/security-awareness-training.md), [Compliance & Audit](../../security-fundamentals/governance-risk-compliance/compliance-audit.md)
- 점검: [AI Security Assessment](../ai-security-assessment/README.md), [AI Security Checklist](../ai-security-assessment/ai-security-checklist.md)

## 출처

| 문서 | 이 문서에서의 사용 |
|------|-------------------|
| *NIST AI RMF 1.0*(*NIST AI 100-1*) | 위험 관리 순환과 조직 문화 |
| *ISO/IEC 42001*, *ISO/IEC 5338* | 관리체계 운영·수명주기 프로세스의 역할(유료 표준은 명칭·역할만) |
| *NIST SP 800-50 Rev. 1* | 학습 프로그램 구조 |

- 운영 흐름, 시작점 표, 역할별 교육·지표 표, 점검 절차, 발견사항 예, 환경별 적용 표는 앞선 01~09 문서의 내용을 바탕으로 이 지식베이스가 재구성한 해설이다. 새로운 표준 사실을 더하지 않았다.
