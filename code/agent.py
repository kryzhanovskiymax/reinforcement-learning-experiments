import torch


class Agent():
    """
    Class for Reinforcement Learning Agent
    """
    
    def act(observation: torch.Tensor) -> torch.Tensor:
        """Function for agents acting

        Args:
            observation (torch.Tensor): environment observation

        Returns:
            torch.Tensor: returns action
        """

    def act_proba(observation: torch.Tensor) -> torch.Tensor:
                """Function for agents acting

        Args:
            observation (torch.Tensor): environment observation

        Returns:
            torch.Tensor: returns actions distribution (action probas)
        """

    def train_step():
        pass