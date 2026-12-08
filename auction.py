# pylint: disable=missing-docstring

from itertools import count

# CLI = Command Line Interface
from utils import Cli


class Auction():

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def bid_choice(self):
        # Input opening bid
        methode=self.cli.prompt("Enter the type of bid you want (enter nothing to move on):")
        return methode
    
    def begin_play(self):
         self.cli.display('Started auction')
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
         return [opening_bid,bidders]

    def suite_play(self, choix, arg):
        opening_bid=arg[0]
        bidders=arg[1]
        if choix == 'Blind':
            standing_bid = opening_bid
            winner = None
            for bidder in bidders:
                 bid = self.cli.prompt(
                 f"Opening bid is {opening_bid}. {bidder} bids:"
                 )
                 bid = int(bid)
                 if bid > standing_bid:
                     standing_bid = bid
                     winner = bidder
            
                # Display winner
                 self.cli.display("\n~~~~~~~~\n")
                 self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")
            
        elif choix == 'English':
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
    auction = Auction()
    auction.suite_play(auction.bid_choice(), auction.begin_play())
