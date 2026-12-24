# Flaky Tests: Theory, Detection, and Management

## 1. What Is a Flaky Test?

A flaky test is an automated test that produces different results when executed against the same code and under apparently equivalent conditions, without a corresponding change in the system under test.

For example:

- The test passes in one CI run but fails in the next.
- The test passes locally but fails in the CI pipeline.
- The test fails during parallel execution but passes when executed alone.
- The test fails on the first attempt but passes on retry.

A flaky test does not necessarily indicate a product defect. The failure might be caused by the test itself, the test data, the environment, or a genuine intermittent application issue.

### Flaky test vs. consistently failing test

| Test behavior | Possible interpretation |
|---|---|
| Always passes | Stable test, assuming the expected behavior is correctly validated |
| Always fails | Potential product defect, test defect, or configuration problem |
| Sometimes passes and sometimes fails | Potential flaky test or intermittent product defect |
| Fails only under specific conditions | Possible race condition, environment issue, data dependency, or product defect |

**Important:** A failure that disappears on retry is a signal for investigation, not proof that the test is flaky. An intermittent product defect can also disappear on retry.

## 2. Why Flaky Test Management Is Important

Flaky tests can reduce the effectiveness of an otherwise valuable automation framework.

### 2.1 CI/CD reliability

When automated tests produce inconsistent results, the pipeline becomes less predictable.

Developers may receive false alarms, investigate failures that cannot be reproduced, or rerun pipelines unnecessarily. This slows down feedback and can delay releases.

### 2.2 Team confidence in automation

If the team frequently sees tests fail for reasons unrelated to actual product defects, they may stop trusting the test results.

Possible consequences:

- Developers start ignoring failed test reports.
- QA spends too much time investigating unstable tests.
- Real defects become harder to distinguish from test noise.
- Automated regression testing loses its value as a release-quality signal.

### 2.3 Faster feedback and lower maintenance cost

Reliable tests help the team detect real defects earlier and reduce manual regression effort.

Flaky-test management improves the signal-to-noise ratio of the automation framework, making test results more useful for developers, QA, and release managers.

### 2.4 Better release decisions

A stable test suite provides more reliable information about release risk.

The goal is not simply to maximize the number of automated tests. The goal is to maintain a trustworthy suite that consistently detects meaningful problems.

## 3. Common Causes of Flaky Tests

| Cause | Example | Possible solution |
|---|---|---|
| Timing and synchronization | UI test clicks a button before it becomes enabled | Use condition-based waits and reliable synchronization |
| Shared test data | Two tests update the same user or order | Generate isolated test data for each test |
| Parallel execution conflicts | Tests modify the same database record | Use unique data and remove shared mutable state |
| Incomplete cleanup | One test leaves data that affects another | Implement reliable cleanup or isolated environments |
| Environment instability | Service is temporarily unavailable | Investigate infrastructure and dependency health |
| External dependencies | Test depends on an unstable third-party API | Use controlled test doubles where appropriate or investigate dependency reliability |
| Race conditions | Application behavior depends on execution timing | Investigate the application and test synchronization |
| Unstable locators | UI test selects an element that changes dynamically | Use stable, meaningful locators |
| Resource constraints | Browser or service becomes slow under CI load | Investigate resource allocation and execution conditions |
| Randomized or time-dependent data | Test depends on current time or uncontrolled random values | Control test inputs and make assumptions explicit |

A flaky test can have more than one cause. For example, parallel execution might expose a shared-data problem that was hidden during sequential execution.

## 4. How to Detect Flaky Tests

### 4.1 Rerun failed tests

A common first step is to rerun failed tests and compare the results.

For example:

- First execution: failed
- Second execution: passed
- Third execution: passed

This indicates inconsistent behavior and should trigger investigation.

However, rerunning only failed tests cannot detect every flaky test. A test may pass initially and fail in another execution.

### 4.2 Repeat tests under controlled conditions

For a suspicious test, compare results under different conditions:

- Run it repeatedly in isolation.
- Run it as part of the complete suite.
- Run it sequentially and in parallel.
- Run it locally and in CI.
- Run it with the same test data and with isolated data.

Change one condition at a time where possible. This helps identify the factor associated with the failure.

### 4.3 Analyze historical results

Historical execution data can help identify tests that frequently fail intermittently.

Useful information includes:

- Test name and unique test identifier
- First-attempt result
- Retry result
- Failure message and stack trace
- Test execution duration
- CI job and test-run identifier
- Environment and browser or service version
- Parallel execution settings
- Test data identifiers, where safe to record

A report should make it possible to distinguish a recurring product defect from a test that frequently fails for unrelated reasons.

## 5. Metrics for Flaky Test Analysis

| Metric | What it tells us |
|---|---|
| First-attempt failure rate | How often tests fail initially |
| Retry recovery rate | How many initial failures pass after retry |
| Flaky test rate | How many unique tests show inconsistent outcomes |
| Consistently failing tests | Tests that fail repeatedly |
| Failure frequency per test | Which tests are most unstable |
| Flakiness trend | Whether reliability is improving or deteriorating |

### Example metrics

Suppose a CI run executes 1,000 tests:

- 20 tests fail on the first attempt.
- 12 of those tests pass on retry.
- 8 remain failed.

The retry recovery rate is:

`12 / 20 × 100% = 60%`

This means 60% of the initial failures recovered on retry.

It does **not** mean that 60% of the test suite is flaky. The 12 recovered failures require further analysis to determine whether they were caused by test instability, intermittent product defects, or environment issues.

For a historical flaky-test rate, define a consistent observation window and a clear rule for classifying a test as flaky. For example, count a test as flaky when it has both passed and failed across repeated executions under comparable conditions.

## 6. How to Investigate a Flaky Test

A systematic investigation is more effective than immediately adding retries.

### Step 1: Confirm the failure

- Review the original error, stack trace, and test report.
- Determine whether the failure is an assertion failure, timeout, infrastructure error, or setup/cleanup issue.
- Check whether the test passed on retry and whether the retry used equivalent conditions.

### Step 2: Reproduce the failure

- Execute the test repeatedly in isolation.
- Execute it as part of the suite.
- Compare local and CI behavior.
- Compare sequential and parallel execution.

The objective is to identify conditions that influence the result.

### Step 3: Check test data and dependencies

Verify that:

- Test data is unique where required.
- Tests do not unexpectedly modify shared records.
- Cleanup uses the same identifiers that were used during setup.
- Fixtures have appropriate scopes.
- External dependencies are available and behaving as expected.
- Tests do not rely on execution order.

For example, if a test creates a user with a fixed email address, parallel executions may conflict when they attempt to create the same user.

A user factory that generates a unique email or identifier for every test execution can eliminate this type of conflict.

### Step 4: Check synchronization and timing

For UI tests:

- Wait for a meaningful application condition rather than an arbitrary delay.
- Check that the expected element is visible, enabled, and ready for interaction.
- Verify that asynchronous requests or transitions have completed.
- Investigate whether the application itself has an intermittent timing issue.

For API and backend tests:

- Verify that asynchronous processing has completed before checking the final state.
- Avoid assuming that a response means all downstream processing is finished.
- Use appropriate polling or event-based synchronization where required.

### Step 5: Identify the root cause and fix it

Possible fixes include:

- Improving test synchronization
- Isolating test data
- Fixing fixture scope
- Improving cleanup
- Removing dependencies between tests
- Correcting unstable locators
- Fixing environment or infrastructure issues
- Reporting an intermittent product defect to developers

### Step 6: Verify the fix

After implementing a solution:

- Run the test repeatedly.
- Run it in isolation and within the suite.
- Run it under the relevant CI conditions.
- Confirm that it remains stable without relying on retries to hide failures.

## 7. How to Handle Flaky Tests in CI/CD

Flaky tests should not be ignored, but an unstable test should not necessarily block every pipeline indefinitely while it is being investigated.

A practical approach is to distinguish between the test's role in release decisions and its current reliability.

### 7.1 Keep the failure visible

When a test fails, preserve:

- The original failure
- Retry results, if retries are enabled
- Logs, screenshots, traces, or other diagnostics
- Test-run and environment information

The original failure should not be overwritten by a successful retry.

### 7.2 Quarantine when justified

A severely unstable test may temporarily be moved to a quarantine or non-blocking suite while the root cause is investigated.

Quarantine should include:

- A documented reason
- An owner responsible for investigation
- A tracking issue
- A review date or deadline
- Continued execution where possible
- A plan to restore the test to the blocking suite

Quarantine is a temporary risk-management measure, not a permanent way to hide test failures.

Critical business workflows should receive special attention. If a flaky test covers a high-risk payment, order, or security workflow, the team should assess the release risk rather than automatically treating it as harmless test noise.

### 7.3 Use retries carefully

Retries can provide useful diagnostic information and reduce disruption from transient failures.

However, retries can also:

- Hide intermittent product defects
- Make the pipeline appear more reliable than it is
- Increase execution time
- Reduce confidence in first-attempt results

If retries are used, report the initial failure and retry outcome separately.

**A test that passes only after retry should not be reported simply as a clean pass.**

### 7.4 Restore tests after fixing the root cause

Once the cause is addressed and stability is verified, return the test to the normal blocking suite.

The long-term goal is to reduce quarantine and retry dependence while maintaining trustworthy pipeline results.

## 8. Practical Pytest Recommendations

### 8.1 Use unique test data

Avoid fixed records when tests can execute concurrently or repeatedly.

```python
import uuid

def create_unique_email():
    return f"qa_{uuid.uuid4().hex}@example.com"
```

Use unique identifiers for users, orders, or other entities when appropriate. Keep cleanup connected to the identifier created by that test.

### 8.2 Avoid unnecessary shared fixture state

A fixture with a broad scope can reuse the same resource across many tests.

For example, a session-scoped mutable user may cause conflicts if multiple tests update it.

Choose fixture scope based on resource lifecycle and isolation requirements, not only performance.

### 8.3 Use condition-based waits in Playwright

```python
page.get_by_role("button", name="Submit").click()

page.get_by_text("Order created successfully").wait_for(
    state="visible",
    timeout=5000,
)
```

Prefer Playwright's built-in auto-waiting and assertions when they fit the scenario. Avoid arbitrary sleeps as a general synchronization strategy.

### 8.4 Capture diagnostics on failure

Pytest hooks such as `pytest_runtest_makereport` can help detect failed test phases and trigger diagnostics.

For UI tests, useful diagnostics may include:

- Screenshot
- Browser trace
- Page URL
- Relevant logs
- Test data identifiers

The implementation should account for fixture teardown and ensure the browser or page is still available when diagnostics are captured.

### 8.5 Use pytest plugins thoughtfully

Plugins such as `pytest-rerunfailures` can support controlled retries, while `pytest-xdist` enables parallel execution.

Neither plugin fixes flaky tests automatically.

Parallel execution can expose shared-data conflicts and race conditions. Retries can make intermittent failures less visible. Both should be used with a clear strategy and appropriate reporting.

## 9. Recommended Flaky Test Management Workflow

```mermaid
flowchart TD
    A[Test failure in CI] --> B[Collect report and diagnostics]
    B --> C{Does it reproduce?}
    C -->|Yes, consistently| D[Investigate product or test defect]
    C -->|No, inconsistent results| E[Investigate possible flakiness]
    E --> F[Check data, timing, dependencies, environment, parallelism]
    F --> G[Identify and fix root cause]
    G --> H[Repeat under controlled conditions]
    H --> I{Stable now?}
    I -->|Yes| J[Return to normal CI suite]
    I -->|No| K[Quarantine temporarily if justified]
    K --> L[Track owner, issue, risk, and review date]
    L --> F
```

## 10. Summary

Flaky tests are important because they reduce the reliability of automated test results and weaken confidence in CI/CD.

A mature automation framework should:

1. Detect inconsistent test behavior.
2. Preserve first-attempt failures and diagnostic information.
3. Investigate test data, timing, dependencies, environment, and parallel execution.
4. Fix the root cause instead of relying on retries.
5. Quarantine unstable tests only when justified, with ownership and a restoration plan.
6. Track reliability trends and continuously improve the test suite.

The main objective is **not to make every pipeline green at any cost**. It is to make pipeline results trustworthy enough to support engineering and release decisions.

## 11. Further Reading

- [Pytest documentation](https://docs.pytest.org/en/stable/)
- [pytest-rerunfailures](https://pytest-rerunfailures.readthedocs.io/en/latest/)
- [pytest-xdist](https://pytest-xdist.readthedocs.io/en/stable/)
- [Playwright Python: Auto-waiting](https://playwright.dev/python/docs/actionability)
- [Playwright Python: Assertions](https://playwright.dev/python/docs/test-assertions)
