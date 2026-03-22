import { BuilderTest, mockBuilderTest } from "./model";

export async function getBuilderTest(testId: string): Promise<BuilderTest> {
  return {
    ...mockBuilderTest,
    id: testId,
  };
}