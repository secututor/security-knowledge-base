---
inclusion: always
---
# 다이어그램 규칙 (Diagram Rules) — 상시 요약

- 그림은 **Mermaid**로 직접 그린다. 신규 SVG는 GitBook 표시 문제가 확인될 때까지 만들지 않는다.
- 모든 Mermaid 그림 첫 줄에 공통 init 줄을 둔다(`kb_check`가 검사). 권장 타입: `sequenceDiagram`, `flowchart`, `stateDiagram-v2`, `classDiagram`, `erDiagram`.
- 그림마다 본문에 **텍스트 설명**을 붙이고, 색만으로 의미를 구분하지 않는다. 그림이 핵심 정보를 유일하게 담지 않게 한다.

그림을 그릴 때는 init 줄 원문, 라벨·간격·설명 노드 규칙, 예시가 있는 `.kiro/skills/kb-write-doc/references/diagrams.md`를 먼저 읽는다.
