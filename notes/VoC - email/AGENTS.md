# Product Management Workspace Rules (`AGENTS.md`)

Whenever drafting, reviewing, or updating Product Management **Features** and **User Stories** in this workspace:

1. **Standardized Feature & User Story Structure**:
   - **Features (`Description`)**: Always include **User Pain Point**, **User Value**, and **Feature Summary**. Put rollup acceptance criteria in the dedicated **Acceptance Criteria** field.
   - **User Stories (`Description`)**: Always include **User Pain Point**, **User Value**, and **User Story** (`As a... I want to... So that...`). When technical heuristics or candidate engineering approaches are discussed, include them as a **Possible Implementation Solution** section inside the story's `Description` rather than creating separate implementation-only stories.
   - **Acceptance Criteria (`Microsoft.VSTS.Common.AcceptanceCriteria`)**: Always place in the dedicated Acceptance Criteria field (never duplicated in `Description`) and ensure every criterion directly validates the User Story and User Value.
2. **Modular "Step-Value" Decomposition**:
   - Evaluate whether Features overlap and should be consolidated, and structure child User Stories into modular, independently deployable steps where each step delivers standalone value to the user.
3. **Proactive Planning Attributes Check**:
   - When preparing Features or User Stories for Azure DevOps, check or ask for:
     1. **Target Iteration / Release Version** (`System.IterationPath`)
     2. **Application / Product Tag** (`System.Tags`, e.g., `BWS Desktop`)
     3. **Priority** (`1-4`)
4. **Azure DevOps Breaking-Change Approval Policy (`Product Management` only)**:
   - Never modify work items outside the `Product Management` project.
   - Explicitly ask for user confirmation before performing **breaking changes**:
     1. Overwriting or replacing existing non-empty Descriptions or Acceptance Criteria.
     2. Changing Work Item State to `Removed` / `Closed` or deleting items.
     3. Re-parenting User Stories or merging/consolidating existing Features.
