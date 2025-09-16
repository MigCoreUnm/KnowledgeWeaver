// src/App.tsx
import { MainLayout } from "./layouts/MainLayout";
import { ComponentPreview } from "./ComponentPreview";
// import { DashboardLayout } from './layouts/DashboardLayout'; // (We will use this later)
function App() {
  return (
    <MainLayout>
      <ComponentPreview />
    </MainLayout>
  );
}

export default App;