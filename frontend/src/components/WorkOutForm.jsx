
import { useState } from "react";
import axios from "axios";

const WorkoutForm = () => {
  const [age, setAge] = useState("");
  const [weight, setWeight] = useState("");
  const [height, setHeight] = useState("");
  const [goal, setGoal] = useState("");
  const [diet, setDiet] = useState("");
  const [plan, setPlan] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault(); // prevent page reload
    setPlan("Generating plan...");

    try {
      const response = await axios.post("https://ai-fitness-app-3.onrender.com/generate", {
        age,
        weight,
        height,
        goal,
        diet,
      });

      setPlan(response.data.plan); // display plan from backend
    } catch (error) {
      console.error(error);
      setPlan("Error generating plan. Make sure backend is running.");
    }
  };

  return (
    <div className="form-container">
      <h1>AI Workout & Diet Planner</h1>
      <form onSubmit={handleSubmit}>
        <input type="number" placeholder="Age" value={age} onChange={e => setAge(e.target.value)} required />
        <input type="number" placeholder="Weight (kg)" value={weight} onChange={e => setWeight(e.target.value)} required />
        <input type="number" placeholder="Height (cm)" value={height} onChange={e => setHeight(e.target.value)} required />
        <input type="text" placeholder="Goal (e.g., muscle gain)" value={goal} onChange={e => setGoal(e.target.value)} required />
        <input type="text" placeholder="Diet (vegetarian / non-vegetarian)" value={diet} onChange={e => setDiet(e.target.value)} required />
        <button type="submit">Generate Plan</button>
      </form>

      {plan && <pre className="plan-output">{plan}</pre>}
    </div>
  );
};

export default WorkoutForm;
