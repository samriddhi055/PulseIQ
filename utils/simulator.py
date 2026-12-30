import pandas as pd
import numpy as np

def simulate_expansion_strategy(
    data,
    strategy_name,
    weights,
    budget,
    acquisition_cost,
    number_of_states,
    number_of_districts,
    state_budget_cap,
    score_threshold,
    merchant_activation_rate,
    employee_capacity,
    employee_salary,
    duration,
    district_stability,
    strategy_frequency
):

    simulation = data.copy()

    # Validate simulation inputs
    assert budget > 0
    assert acquisition_cost > 0
    assert number_of_states > 0
    assert number_of_districts >= number_of_states
    assert 0 < state_budget_cap <= 1
    assert 0 < merchant_activation_rate <= 1
    assert employee_capacity > 0
    assert duration > 0

    # Calculate strategy-specific opportunity score
    simulation["Strategy_Score"] = 0.0

    for feature, weight in weights.items():

        simulation["Strategy_Score"] += (
            simulation[f"{feature}_Score"] * weight
        )

    # Merge recommendation stability
    simulation = simulation.merge(
        district_stability[[
            "State",
            "District",
            "Selection_Frequency_Pct"
        ]],
        on=["State", "District"],
        how="left",
        validate="one_to_one"
    )

    simulation["Selection_Frequency_Pct"] = (
        simulation["Selection_Frequency_Pct"].fillna(0)
    )

    # Merge main strategy selection frequency
    simulation = simulation.merge(
        strategy_frequency,
        on=["State", "District"],
        how="left",
        validate="one_to_one"
    )

    simulation["Main_Strategies_Selected"] = (
        simulation["Main_Strategies_Selected"].fillna(0)
    )

    # Filter eligible expansion candidates
    candidates = simulation[
        (simulation["Strategy_Score"] >= score_threshold) &
        (simulation["National_Additional_Merchants"] > 0)
    ].copy()

    # Identify robust recommendations
    candidates["Robust_Recommendation"] = (
        (candidates["Selection_Frequency_Pct"] >= 80) &
        (candidates["Main_Strategies_Selected"] >= 4)
    )

    # Calculate allocation weights
    candidates["Allocation_Weight"] = (
        candidates["Strategy_Score"] / 100
    ) * (
        0.7 + 0.3 *
        candidates["Selection_Frequency_Pct"] / 100
    )

    # Sort candidates by strategy priority
    candidates = candidates.sort_values(
        by=[
            "Robust_Recommendation",
            "Allocation_Weight",
            "National_Additional_Merchants",
            "State",
            "District"
        ],
        ascending=[False, False, False, True, True]
    ).reset_index(drop=True)

    # Select target states
    selected_states = (
        candidates.drop_duplicates(subset=["State"])
        .head(number_of_states)["State"]
        .tolist()
    )

    filtered_candidates = candidates[
        candidates["State"].isin(selected_states)
    ].copy()

    # Ensure representation of each selected state
    first_districts = filtered_candidates.drop_duplicates(
        subset=["State"]
    )

    remaining_districts = filtered_candidates.drop(
        index=first_districts.index
    )

    remaining_slots = max(
        0,
        number_of_districts - len(first_districts)
    )

    # Final district shortlist
    allocation = pd.concat(
        [
            first_districts,
            remaining_districts.head(remaining_slots)
        ],
        ignore_index=True
    )

    allocation = allocation.sort_values(
        by=["Robust_Recommendation", "Allocation_Weight"],
        ascending=[False, False]
    ).reset_index(drop=True)

    # Calculate acquisition limits
    affordable_merchants = int(
        np.floor(budget / acquisition_cost)
    )

    state_capacity = int(
        np.floor(
            budget * state_budget_cap / acquisition_cost
        )
    )

    allocation["District_Capacity"] = (
        allocation["National_Additional_Merchants"]
        .clip(lower=0)
        .astype(int)
    )

    allocation["Allocated_Merchants"] = 0

    state_tracker = {
        state: 0 for state in selected_states
    }

    remaining = affordable_merchants

    # Initial allocation
    for idx in allocation.index:

        if remaining <= 0:
            break

        state = allocation.at[idx, "State"]

        if (
            allocation.at[idx, "District_Capacity"] > 0
            and state_tracker[state] < state_capacity
        ):

            allocation.at[idx, "Allocated_Merchants"] = 1

            state_tracker[state] += 1

            remaining -= 1

    # Iterative weighted allocation
    while remaining > 0:

        available_indices = [
            idx for idx in allocation.index

            if allocation.at[idx, "Allocated_Merchants"]
            < allocation.at[idx, "District_Capacity"]

            and state_tracker[allocation.at[idx, "State"]]
            < state_capacity
        ]

        if not available_indices:
            break

        available_weights = allocation.loc[
            available_indices, "Allocation_Weight"
        ]

        total_available_weight = available_weights.sum()

        if total_available_weight <= 0:
            break

        proposed = (
            available_weights /
            total_available_weight *
            remaining
        )

        allocated_round = 0

        for idx in available_indices:

            state = allocation.at[idx, "State"]

            district_remaining = (
                allocation.at[idx, "District_Capacity"]
                - allocation.at[idx, "Allocated_Merchants"]
            )

            state_remaining = (
                state_capacity - state_tracker[state]
            )

            amount = min(
                int(np.floor(proposed.loc[idx])),
                district_remaining,
                state_remaining,
                remaining
            )

            if amount > 0:

                allocation.at[
                    idx, "Allocated_Merchants"
                ] += amount

                state_tracker[state] += amount

                remaining -= amount

                allocated_round += amount

        # Allocate remaining individual merchant slots
        if allocated_round == 0:

            idx = proposed.idxmax()

            state = allocation.at[idx, "State"]

            allocation.at[idx, "Allocated_Merchants"] += 1

            state_tracker[state] += 1

            remaining -= 1

    # Calculate financial metrics
    allocation["Strategy"] = strategy_name

    allocation["Allocated_Budget"] = (
        allocation["Allocated_Merchants"] *
        acquisition_cost
    )

    allocation["Budget_Share_Pct"] = (
        allocation["Allocated_Budget"] / budget
    ) * 100

    # Calculate activation metrics
    allocation["Expected_Active_Merchants"] = (
        allocation["Allocated_Merchants"] *
        merchant_activation_rate
    )

    # Calculate workforce requirements
    allocation["Employees_Required"] = np.ceil(
        allocation["Allocated_Merchants"] /
        employee_capacity
    ).astype(int)

    allocation["Workforce_Salary_Cost"] = (
        allocation["Employees_Required"] *
        employee_salary *
        duration
    )

    # Calculate merchant coverage impact
    allocation["Projected_Merchants"] = (
        allocation["Registered_Merchants"] +
        allocation["Allocated_Merchants"]
    )

    allocation["Remaining_Merchant_Gap"] = (
        allocation["District_Capacity"] -
        allocation["Allocated_Merchants"]
    ).clip(lower=0)

    allocation["Gap_Covered_Pct"] = (
        allocation["Allocated_Merchants"] /
        allocation["District_Capacity"].replace(0, np.nan)
    ) * 100

    allocation["Projected_Users_Per_Merchant"] = (
        allocation["Registered_Users"] /
        allocation["Projected_Merchants"].replace(0, np.nan)
    )

    allocation["Coverage_Improvement_Pct"] = (
        1 - (
            allocation["Projected_Users_Per_Merchant"] /
            allocation["Users_Per_Merchant"].replace(0, np.nan)
        )
    ) * 100

    # Select funded districts
    funded = allocation[
        allocation["Allocated_Merchants"] > 0
    ].copy()

    # Calculate overall results
    allocated = funded["Allocated_Merchants"].sum()

    expenditure = funded["Allocated_Budget"].sum()

    expected_active = funded[
        "Expected_Active_Merchants"
    ].sum()

    selected_gap = allocation["District_Capacity"].sum()

    common_market_gap = (
        data["National_Additional_Merchants"]
        .clip(lower=0)
        .sum()
    )

    employees = funded["Employees_Required"].sum()

    salary_cost = funded["Workforce_Salary_Cost"].sum()

    # Calculate allocation-weighted business metrics
    def weighted_average(column):

        valid = funded[column].notna()

        if not valid.any():
            return np.nan

        return np.average(
            funded.loc[valid, column],
            weights=funded.loc[valid, "Allocated_Merchants"]
        )

    # Calculate geographical concentration
    state_budget = funded.groupby("State")[
        "Allocated_Budget"
    ].sum()

    state_shares = (
        state_budget / expenditure
        if expenditure > 0
        else pd.Series(dtype=float)
    )

    concentration_hhi = (
        (state_shares ** 2).sum() * 10000
        if expenditure > 0 else np.nan
    )

    # Create strategy summary
    summary = {

        "Strategy": strategy_name,

        "Available_Budget": budget,

        "Allocated_Budget": expenditure,

        "Remaining_Budget": budget - expenditure,

        "Budget_Utilisation_Pct":
            expenditure / budget * 100,

        "States_Covered":
            funded["State"].nunique(),

        "Districts_Covered":
            len(funded),

        "Merchants_Allocated":
            allocated,

        "Expected_Active_Merchants":
            expected_active,

        "Employees_Required":
            employees,

        "Workforce_Salary_Cost":
            salary_cost,

        "Salary_Within_Acquisition_Budget":
            salary_cost <= expenditure,

        "Cost_Per_Active_Merchant":
            expenditure / expected_active
            if expected_active > 0 else np.nan,

        "Selected_Merchant_Gap":
            selected_gap,

        "Selected_Gap_Covered_Pct":
            allocated / selected_gap * 100
            if selected_gap > 0 else np.nan,

        "Overall_Eligible_Gap_Covered_Pct":
            allocated / common_market_gap * 100
            if common_market_gap > 0 else np.nan,

        "Weighted_User_Growth_Pct":
            weighted_average("User_YoY_Growth_Pct"),

        "Weighted_Merchant_Gap_Pct":
            weighted_average("National_Merchant_Gap_Pct"),

        "Weighted_Transactions_Per_User":
            weighted_average("Transactions_Per_User"),

        "Weighted_Selection_Frequency_Pct":
            weighted_average("Selection_Frequency_Pct"),

        "Weighted_Coverage_Improvement_Pct":
            weighted_average("Coverage_Improvement_Pct"),

        "Robust_Districts_Selected":
            int(funded["Robust_Recommendation"].sum()),

        "State_Allocation_HHI":
            concentration_hhi,

        "Largest_State_Budget_Share_Pct":
            state_shares.max() * 100
            if expenditure > 0 else np.nan
    }

    # Validate strategy constraints
    assert expenditure <= budget + 0.01

    assert allocated <= affordable_merchants

    assert funded["State"].nunique() <= number_of_states

    assert len(funded) <= number_of_districts

    assert (
        allocation["Allocated_Merchants"] >= 0
    ).all()

    assert (
        allocation["Allocated_Merchants"]
        <= allocation["District_Capacity"]
    ).all()

    assert (
        state_budget <= budget * state_budget_cap + 0.01
    ).all()

    return allocation, summary
