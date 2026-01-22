
import pulp

def optimize_one_period(forecast, plants=None, demand_scaling=1.0):
    if plants is None:
        plants=[{"name":"Plant_A","capacity":1000,"unit_cost":5.0,"min_prod":0},
                {"name":"Plant_B","capacity":800,"unit_cost":6.0,"min_prod":0},
                {"name":"Plant_C","capacity":500,"unit_cost":4.5,"min_prod":0}]
    total_demand=float(max(0,forecast*demand_scaling))
    prob=pulp.LpProblem("Prod", pulp.LpMinimize)
    vars_prod={p["name"]:pulp.LpVariable(f"prod_{p['name']}",0,p["capacity"]) for p in plants}
    prob+=pulp.lpSum([vars_prod[p["name"]]*p["unit_cost"] for p in plants])
    prob+=pulp.lpSum([vars_prod[p["name"]] for p in plants])>=total_demand
    for p in plants:
        if p.get("min_prod",0)>0:
            prob+=vars_prod[p["name"]]>=p["min_prod"]
    prob.solve(pulp.PULP_CBC_CMD(msg=0))
    return {"status": pulp.LpStatus[prob.status],
            "objective": pulp.value(prob.objective),
            "allocations": {n:float(v.value()) for n,v in vars_prod.items()},
            "forecast_used": float(forecast)}
