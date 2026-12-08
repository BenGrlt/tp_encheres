# pylint: disable=missing-docstring



from itertools import count

# CLI = Command Line Interface
from utils import Cli


class EnglishAuction():

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def play(self):
        # Input opening bid
        self.cli.display('Started auction of type: Blind')
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")

        # Input bidders
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")

        # Collect bids
        standing_bid = opening_bid
        winner = None
        current_winner=None
        while winner==None:
            W=[1 for i in range(len(bidders))]
            indice=0
            for bidder in bidders:
                bid = self.cli.prompt(
                    f"Opening bid is {opening_bid}. {bidder} bids:"
                )
                
                if not bid:
                     W[indice]=0
                elif int(bid) > standing_bid:
                    bid = int(bid)
                    standing_bid = bid
                    current_winner=bidder
                indice+=1
            L=[0 for k in range(len(W))]
            if L==W:
                 winner=True
            self.cli.display(f"Highest bid is: {standing_bid}")


                

        # Display winner
        self.cli.display("\n~~~~~~~~\n")
        self.cli.display(f"Winner is {current_winner}. Winning bid is {standing_bid}.")


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()
