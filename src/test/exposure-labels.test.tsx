import { render, screen, cleanup } from "@testing-library/react";
import { afterEach, describe, expect, it } from "vitest";
import ResultsSidebar from "../components/ResultsSidebar";
import RiskScore from "../components/RiskScore";

afterEach(cleanup);

describe("prototype exposure labels", () => {
  it("does not present a simulated password flag as a detected breach", () => {
    render(<ResultsSidebar result={{
      username: "test_user",
      details: [{ name: "Example", confidence: 80 }],
      exposure: { password_leaked: true },
    }} />);
    expect(screen.getByText(/no breach check performed/i)).toBeInTheDocument();
    expect(screen.getByText(/ownership unverified/i)).toBeInTheDocument();
    expect(screen.queryByText(/confidence: 80%/i)).not.toBeInTheDocument();
  });

  it("does not imply a person is safe when no flags are returned", () => {
    render(<ResultsSidebar result={{ username: "test_user", exposure: {} }} />);
    expect(screen.getByText(/does not establish safety/i)).toBeInTheDocument();
  });

  it("labels the score as an illustrative heuristic", () => {
    render(<RiskScore result={{ riskScore: 25, riskLevel: "Low" }} />);
    expect(screen.getByText("25/100")).toBeInTheDocument();
    expect(screen.getByText(/not a validated security or breach assessment/i)).toBeInTheDocument();
  });
});
