class Rephraser:
    """
    A class to handle rephrasing of PR messages for influencer marketing personalization.
    """

    def rephrase(self, base_message: str, influencer_name: str, influencer_description: str) -> str:
        """
        Rephrase the base PR message to personalize it for a specific influencer.

        Args:
            base_message (str): The original PR message.
            influencer_name (str): The name of the influencer.
            influencer_description (str): A short description of the influencer's niche, style, or audience.

        Returns:
            str: A personalized and rephrased PR message.
        """
        # Example logic for rephrasing (to be expanded based on requirements)
        personalized_message = (
            f"Hi {influencer_name}, we love your work in {influencer_description}! "
            f"We think our message aligns perfectly with your audience. {base_message}"
        )
        return personalized_message