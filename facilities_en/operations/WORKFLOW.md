# Operational workflow — adapted example

English | [简体中文](../../facilities/operations/WORKFLOW.md)

1. Confirm the goal, owning facility, and current evidence. Read only what is necessary to distinguish configuration, implementation, and running state.
2. Prepare the exact change scope, validation evidence, and recovery method. Distinguish source editing, deployment, activation, and adoption.
3. Validate executable mechanisms using synthetic tests and a dedicated integration environment, comparing actual results with acceptance criteria.
4. Obtain owner authorization for the relevant production operation, coordinate maintenance through shared locks, and preserve work in progress.
5. Verify actual behavior and update authoritative documentation. Keep unobserved matters explicitly unverified.

When the assistant cannot perform an authorized host-side step, prepare minimal, reviewable commands or temporary tools for the owner and request only the results needed for acceptance. Update affected documentation as part of the same change.
